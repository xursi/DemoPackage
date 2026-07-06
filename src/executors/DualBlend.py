import os
import cv2
import sys
import numpy as np

sys.path.append(os.path.join(os.path.dirname(__file__), "../../../../"))

from sdks.novavision.src.media.image import Image
from sdks.novavision.src.base.component import Component
from sdks.novavision.src.helper.executor import Executor

from components.DemoPackage.src.utils.response import build_dual_response
from components.DemoPackage.src.models.PackageModel import PackageModel


class DualBlend(Component):
    def __init__(self, request, bootstrap):
        super().__init__(request, bootstrap)

        self.request.model = PackageModel(**self.request.data)

        self.type = self.request.get_param("configBlendType")

        self.image_a = self.request.get_param("inputImageA")
        self.image_b = self.request.get_param("inputImageB")

        self.load_parameters()

    def load_parameters(self):
        if self.type == "WeightedBlend":
            self.alpha = float(self.request.get_param("alpha"))
            self.blend_color = bool(self.request.get_param("blendColor"))
        elif self.type == "WatermarkBlend":
            self.logo_scale = float(self.request.get_param("logoScale"))
            self.position = self.request.get_param("position")

    @staticmethod
    def bootstrap(config: dict) -> dict:
        return {}

    def process(self, img_a_val, img_b_val):
        img_a = np.asarray(img_a_val).astype(np.uint8)
        img_b = np.asarray(img_b_val).astype(np.uint8)

        if self.type == "WeightedBlend":
            if not self.blend_color:
                if len(img_a.shape) == 3:
                    img_a = cv2.cvtColor(img_a, cv2.COLOR_BGR2GRAY)
                if len(img_b.shape) == 3:
                    img_b = cv2.cvtColor(img_b, cv2.COLOR_BGR2GRAY)

            h, w = img_a.shape[:2]
            if img_b.shape[:2] != (h, w):
                img_b = cv2.resize(img_b, (w, h))

            out_a = cv2.addWeighted(img_a, self.alpha, img_b, 1.0 - self.alpha, 0)
            out_b = cv2.absdiff(img_a, img_b)

            return out_a, out_b

        elif self.type == "WatermarkBlend":
            bg = img_a.copy()
            logo = img_b.copy()

            bg_h, bg_w = bg.shape[:2]
            logo_h, logo_w = logo.shape[:2]

            new_logo_w = int(bg_w * self.logo_scale)
            if new_logo_w < 1:
                new_logo_w = 1
            new_logo_h = int(logo_h * (new_logo_w / logo_w))
            if new_logo_h < 1:
                new_logo_h = 1

            logo_resized = cv2.resize(logo, (new_logo_w, new_logo_h))

            if self.position == "TOP_LEFT":
                y_offset, x_offset = 10, 10
            else:  # BOTTOM_RIGHT
                y_offset = bg_h - new_logo_h - 10
                x_offset = bg_w - new_logo_w - 10

            y_offset = max(0, min(y_offset, bg_h - new_logo_h))
            x_offset = max(0, min(x_offset, bg_w - new_logo_w))

            if len(bg.shape) == 3 and len(logo_resized.shape) == 2:
                logo_resized_3ch = cv2.cvtColor(logo_resized, cv2.COLOR_GRAY2BGR)
                bg[y_offset:y_offset+new_logo_h, x_offset:x_offset+new_logo_w] = logo_resized_3ch
            elif len(bg.shape) == 2 and len(logo_resized.shape) == 3:
                logo_resized_gray = cv2.cvtColor(logo_resized, cv2.COLOR_BGR2GRAY)
                bg[y_offset:y_offset+new_logo_h, x_offset:x_offset+new_logo_w] = logo_resized_gray
            else:
                bg[y_offset:y_offset+new_logo_h, x_offset:x_offset+new_logo_w] = logo_resized

            return bg, logo_resized

        return img_a, img_b

    def run(self):
        img_a = Image.get_frame(
            img=self.image_a,
            redis_db=self.redis_db
        )

        img_b = Image.get_frame(
            img=self.image_b,
            redis_db=self.redis_db
        )

        val_a, val_b = self.process(img_a.value, img_b.value)
        img_a.value = val_a
        img_b.value = val_b

        self.output_a = Image.set_frame(
            img=img_a,
            package_uID=self.uID,
            redis_db=self.redis_db
        )

        self.output_b = Image.set_frame(
            img=img_b,
            package_uID=self.uID,
            redis_db=self.redis_db
        )

        return build_dual_response(context=self)


if __name__ == "__main__":
    Executor(sys.argv[1]).run()
