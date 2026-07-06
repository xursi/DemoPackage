import requests
import os
import sys
import cv2
import numpy as np
import json

sys.path.append(os.path.join(os.path.dirname(__file__), '../../../'))
sys.path.append(os.path.join(os.path.dirname(__file__), '../../'))
sys.path.append(os.path.join(os.path.dirname(__file__), 'mock_sdks'))

# Import from our DemoPackage
from components.DemoPackage.src.models.PackageModel import (
    PackageModel,
    PackageConfigs,
    ConfigExecutor,
    
    # SingleFilter imports
    SingleFilterExecutor,
    SingleFilterRequest,
    SingleFilterInputs,
    SingleFilterConfigs,
    ConfigFilterType,
    ConfigGaussianFilter,
    ConfigKernelSize,
    ConfigBorderType,
    BorderDefault,
    InputImage,
    
    # DualBlend imports
    DualBlendExecutor,
    DualBlendRequest,
    DualBlendInputs,
    DualBlendConfigs,
    ConfigBlendType,
    ConfigWeightedBlend,
    ConfigAlpha,
    ConfigBlendColor,
    BlendColorTrue,
    InputImageA,
    InputImageB
)

from sdks.novavision.src.base.model import Image
try:
    from sdks.novavision.src.media.image import Image as image_helper
except ImportError:
    image_helper = None


ENDPOINT_URL = "http://127.0.0.1:8000/api"

def get_mock_image():
    # Load an image and mock an Image object
    img_path = os.path.join(os.path.dirname(os.path.dirname(__file__)), "resources", "yorkshire_terrier.jpg")
    if os.path.exists(img_path):
        imread = cv2.imread(img_path)
    else:
        imread = np.zeros((100, 100, 3), dtype=np.uint8)
        
    image_obj = Image(
        name="DemoImage",
        uID="001",
        mimeType="image/jpg",
        encoding="bytes",
        value=imread,
        type="Image"
    )
    if image_helper is not None:
        image_obj = image_helper.encode64(image_obj)
    return image_obj

def infer_single():
    print("--- Preparing Request for SingleFilter ---")
    image_obj = get_mock_image()
    inputImage = InputImage(value=image_obj)
    
    kernelSize = ConfigKernelSize(value=5)
    borderDefault = BorderDefault(value="BORDER_DEFAULT")
    borderType = ConfigBorderType(value=borderDefault)
    gaussianFilter = ConfigGaussianFilter(kernelSize=kernelSize, borderType=borderType)
    filterType = ConfigFilterType(value=gaussianFilter)
    
    inputs = SingleFilterInputs(inputImage=inputImage)
    configs = SingleFilterConfigs(configFilterType=filterType)
    
    req = SingleFilterRequest(inputs=inputs, configs=configs)
    executor_val = SingleFilterExecutor(value=req)
    
    executor = ConfigExecutor(value=executor_val)
    packageConfigs = PackageConfigs(executor=executor)
    
    request_model = PackageModel(configs=packageConfigs, name="DemoPackage")
    request_json = json.loads(request_model.json())
    print("SingleFilter request JSON built successfully:")
    print(json.dumps(request_json, indent=2))

def infer_dual():
    print("--- Preparing Request for DualBlend ---")
    image_obj_a = get_mock_image()
    image_obj_b = get_mock_image()
    
    inputImageA = InputImageA(value=image_obj_a)
    inputImageB = InputImageB(value=image_obj_b)
    
    alpha = ConfigAlpha(value=0.6)
    blendColorTrue = BlendColorTrue(value=True)
    blendColor = ConfigBlendColor(value=blendColorTrue)
    weightedBlend = ConfigWeightedBlend(alpha=alpha, blendColor=blendColor)
    blendType = ConfigBlendType(value=weightedBlend)
    
    inputs = DualBlendInputs(inputImageA=inputImageA, inputImageB=inputImageB)
    configs = DualBlendConfigs(configBlendType=blendType)
    
    req = DualBlendRequest(inputs=inputs, configs=configs)
    executor_val = DualBlendExecutor(value=req)
    
    executor = ConfigExecutor(value=executor_val)
    packageConfigs = PackageConfigs(executor=executor)
    
    request_model = PackageModel(configs=packageConfigs, name="DemoPackage")
    request_json = json.loads(request_model.json())
    print("\nDualBlend request JSON built successfully:")
    print(json.dumps(request_json, indent=2))

if __name__ == "__main__":
    infer_single()
    infer_dual()
