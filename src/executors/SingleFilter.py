import os
import cv2
import sys
import numpy as np

sys.path.append(os.path.join(os.path.dirname(__file__), "../../../../"))

from sdks.novavision.src.media.image import Image
from sdks.novavision.src.base.component import Component
from sdks.novavision.src.helper.executor import Executor

from components.DemoPackage.src.utils.response import build_response
from components.DemoPackage.src.models.PackageModel import PackageModel


class SingleFilter(Component):
    def __init__(self, request, bootstrap):
        super().__init__(request, bootstrap)

        self.request.model = PackageModel(**self.request.data)

        self.type = self.request.get_param("configFilterType")
        self.images = self.request.get_param("inputImage")

        self.load_parameters()

    def load_parameters(self):
        if self.type == "GaussianFilter":
            self.kernel_size = int(self.request.get_param("kernelSize"))
            self.border_type = self.request.get_param("borderType")
        elif self.type == "ResizeFilter":
            self.scale = float(self.request.get_param("scale"))
            self.interpolation = self.request.get_param("interpolation")

    @staticmethod
    def bootstrap(config: dict) -> dict:
        return {}

    def apply_filter(self, image):
        image = np.asarray(image).astype(np.uint8)

        if self.type == "GaussianFilter":
            # Ensure kernel size is odd
            k = self.kernel_size
            if k < 3:
                k = 3
            if k % 2 == 0:
                k += 1

            border_map = {
                "BORDER_DEFAULT": cv2.BORDER_DEFAULT,
                "BORDER_REPLICATE": cv2.BORDER_REPLICATE
            }
            border = border_map.get(self.border_type, cv2.BORDER_DEFAULT)

            return cv2.GaussianBlur(image, (k, k), 0, borderType=border)

        elif self.type == "ResizeFilter":
            interp_map = {
                "INTER_LINEAR": cv2.INTER_LINEAR,
                "INTER_NEAREST": cv2.INTER_NEAREST
            }
            interp = interp_map.get(self.interpolation, cv2.INTER_LINEAR)

            # Resize the image using scale factors
            new_image = cv2.resize(
                image,
                (0, 0),
                fx=self.scale,
                fy=self.scale,
                interpolation=interp
            )
            return new_image

        return image

    def run(self):
        img = Image.get_frame(img=self.images, redis_db=self.redis_db)

        img.value = self.apply_filter(img.value)

        self.image = Image.set_frame(
            img=img,
            package_uID=self.uID,
            redis_db=self.redis_db
        )

        packageModel = build_response(context=self)
        return packageModel


if __name__ == "__main__":
    Executor(sys.argv[1]).run()
