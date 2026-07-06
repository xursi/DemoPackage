from pydantic import Field, validator
from typing import List, Union, Literal

from sdks.novavision.src.base.model import (
    Package,
    Image,
    Inputs,
    Configs,
    Outputs,
    Response,
    Request,
    Output,
    Input,
    Config,
)

try:
    from sdks.novavision.src.base.model import Images
except ImportError:
    Images = Image


ImageValue = Union[Images, Image, List[Image]]


class InputImage(Input):
    name: Literal["inputImage"] = "inputImage"
    value: ImageValue
    type: Literal["Images"] = "Images"

    class Config:
        title = "Image"


class InputImageA(Input):
    name: Literal["inputImageA"] = "inputImageA"
    value: ImageValue
    type: Literal["Images"] = "Images"

    class Config:
        title = "Image A"


class InputImageB(Input):
    name: Literal["inputImageB"] = "inputImageB"
    value: ImageValue
    type: Literal["Images"] = "Images"

    class Config:
        title = "Image B"


class OutputImage(Output):
    name: Literal["outputImage"] = "outputImage"
    value: ImageValue
    type: Literal["Images"] = "Images"

    class Config:
        title = "Image"


class OutputImageA(Output):
    name: Literal["outputImageA"] = "outputImageA"
    value: ImageValue
    type: Literal["Images"] = "Images"

    class Config:
        title = "Output Image A"


class OutputImageB(Output):
    name: Literal["outputImageB"] = "outputImageB"
    value: ImageValue
    type: Literal["Images"] = "Images"

    class Config:
        title = "Output Image B"


# --- Single Filter Fields ---

class ConfigKernelSize(Config):
    name: Literal["kernelSize"] = "kernelSize"
    value: int = Field(default=5, ge=3, le=51)
    type: Literal["number"] = "number"
    field: Literal["textInput"] = "textInput"
    placeHolder: Literal["odd integers between [3, 51]"] = "odd integers between [3, 51]"

    @validator("value")
    def validate_odd_integer_range(cls, value):
        if value % 2 == 0:
            raise ValueError("Invalid value: must be an odd integer between 3 and 51")
        if value < 3 or value > 51:
            raise ValueError("Invalid value: must be an odd integer between 3 and 51")
        return value

    class Config:
        title = "Kernel Size"
        json_schema_extra = {
            "shortDescription": "Size of the gaussian kernel"
        }


class BorderDefault(Config):
    name: Literal["BORDER_DEFAULT"] = "BORDER_DEFAULT"
    value: Literal["BORDER_DEFAULT"] = "BORDER_DEFAULT"
    type: Literal["string"] = "string"
    field: Literal["option"] = "option"

    class Config:
        title = "Default Border"


class BorderReplicate(Config):
    name: Literal["BORDER_REPLICATE"] = "BORDER_REPLICATE"
    value: Literal["BORDER_REPLICATE"] = "BORDER_REPLICATE"
    type: Literal["string"] = "string"
    field: Literal["option"] = "option"

    class Config:
        title = "Replicate Border"


class ConfigBorderType(Config):
    name: Literal["borderType"] = "borderType"
    value: Union[BorderDefault, BorderReplicate]
    type: Literal["object"] = "object"
    field: Literal["dropdownlist"] = "dropdownlist"

    class Config:
        title = "Border Type"
        json_schema_extra = {
            "shortDescription": "Border padding method"
        }


class ConfigScale(Config):
    name: Literal["scale"] = "scale"
    value: float = Field(default=1.0, ge=0.1, le=3.0)
    type: Literal["number"] = "number"
    field: Literal["textInput"] = "textInput"
    placeHolder: Literal["float between [0.1, 3.0]"] = "float between [0.1, 3.0]"

    class Config:
        title = "Scale Factor"
        json_schema_extra = {
            "shortDescription": "Rescale factor for width and height"
        }


class InterLinear(Config):
    name: Literal["INTER_LINEAR"] = "INTER_LINEAR"
    value: Literal["INTER_LINEAR"] = "INTER_LINEAR"
    type: Literal["string"] = "string"
    field: Literal["option"] = "option"

    class Config:
        title = "Bilinear"


class InterNearest(Config):
    name: Literal["INTER_NEAREST"] = "INTER_NEAREST"
    value: Literal["INTER_NEAREST"] = "INTER_NEAREST"
    type: Literal["string"] = "string"
    field: Literal["option"] = "option"

    class Config:
        title = "Nearest"


class ConfigInterpolation(Config):
    name: Literal["interpolation"] = "interpolation"
    value: Union[InterLinear, InterNearest]
    type: Literal["object"] = "object"
    field: Literal["dropdownlist"] = "dropdownlist"

    class Config:
        title = "Interpolation Mode"


# --- Single Filter Dependent Options ---

class ConfigGaussianFilter(Config):
    name: Literal["GaussianFilter"] = "GaussianFilter"
    kernelSize: ConfigKernelSize
    borderType: ConfigBorderType
    value: Literal["GaussianFilter"] = "GaussianFilter"
    type: Literal["string"] = "string"
    field: Literal["option"] = "option"

    class Config:
        title = "Gaussian Filter"


class ConfigResizeFilter(Config):
    name: Literal["ResizeFilter"] = "ResizeFilter"
    scale: ConfigScale
    interpolation: ConfigInterpolation
    value: Literal["ResizeFilter"] = "ResizeFilter"
    type: Literal["string"] = "string"
    field: Literal["option"] = "option"

    class Config:
        title = "Resize Filter"


class ConfigFilterType(Config):
    name: Literal["configFilterType"] = "configFilterType"
    value: Union[ConfigGaussianFilter, ConfigResizeFilter]
    type: Literal["object"] = "object"
    field: Literal["dependentDropdownlist"] = "dependentDropdownlist"

    class Config:
        title = "Filter Type"
        json_schema_extra = {
            "shortDescription": "Choose single image filter method"
        }


# --- Dual Blend Fields ---

class ConfigAlpha(Config):
    name: Literal["alpha"] = "alpha"
    value: float = Field(default=0.5, ge=0.0, le=1.0)
    type: Literal["number"] = "number"
    field: Literal["textInput"] = "textInput"
    placeHolder: Literal["float between [0.0, 1.0]"] = "float between [0.0, 1.0]"

    class Config:
        title = "Alpha"
        json_schema_extra = {
            "shortDescription": "Weight of the first image"
        }


class BlendColorFalse(Config):
    name: Literal["False"] = "False"
    value: Literal[False] = False
    type: Literal["bool"] = "bool"
    field: Literal["option"] = "option"

    class Config:
        title = "Grayscale Blend"


class BlendColorTrue(Config):
    name: Literal["True"] = "True"
    value: Literal[True] = True
    type: Literal["bool"] = "bool"
    field: Literal["option"] = "option"

    class Config:
        title = "Color Blend"


class ConfigBlendColor(Config):
    name: Literal["blendColor"] = "blendColor"
    value: Union[BlendColorTrue, BlendColorFalse]
    type: Literal["object"] = "object"
    field: Literal["dropdownlist"] = "dropdownlist"

    class Config:
        title = "Blend Color Mode"


class ConfigLogoScale(Config):
    name: Literal["logoScale"] = "logoScale"
    value: float = Field(default=0.2, ge=0.05, le=0.5)
    type: Literal["number"] = "number"
    field: Literal["textInput"] = "textInput"
    placeHolder: Literal["float between [0.05, 0.5]"] = "float between [0.05, 0.5]"

    class Config:
        title = "Watermark Scale"


class PosTopLeft(Config):
    name: Literal["TOP_LEFT"] = "TOP_LEFT"
    value: Literal["TOP_LEFT"] = "TOP_LEFT"
    type: Literal["string"] = "string"
    field: Literal["option"] = "option"

    class Config:
        title = "Top Left"


class PosBottomRight(Config):
    name: Literal["BOTTOM_RIGHT"] = "BOTTOM_RIGHT"
    value: Literal["BOTTOM_RIGHT"] = "BOTTOM_RIGHT"
    type: Literal["string"] = "string"
    field: Literal["option"] = "option"

    class Config:
        title = "Bottom Right"


class ConfigPosition(Config):
    name: Literal["position"] = "position"
    value: Union[PosTopLeft, PosBottomRight]
    type: Literal["object"] = "object"
    field: Literal["dropdownlist"] = "dropdownlist"

    class Config:
        title = "Watermark Position"


# --- Dual Blend Dependent Options ---

class ConfigWeightedBlend(Config):
    name: Literal["WeightedBlend"] = "WeightedBlend"
    alpha: ConfigAlpha
    blendColor: ConfigBlendColor
    value: Literal["WeightedBlend"] = "WeightedBlend"
    type: Literal["string"] = "string"
    field: Literal["option"] = "option"

    class Config:
        title = "Weighted Blend"


class ConfigWatermarkBlend(Config):
    name: Literal["WatermarkBlend"] = "WatermarkBlend"
    logoScale: ConfigLogoScale
    position: ConfigPosition
    value: Literal["WatermarkBlend"] = "WatermarkBlend"
    type: Literal["string"] = "string"
    field: Literal["option"] = "option"

    class Config:
        title = "Watermark Blend"


class ConfigBlendType(Config):
    name: Literal["configBlendType"] = "configBlendType"
    value: Union[ConfigWeightedBlend, ConfigWatermarkBlend]
    type: Literal["object"] = "object"
    field: Literal["dependentDropdownlist"] = "dependentDropdownlist"

    class Config:
        title = "Blend Type"


# --- Executor Declarations ---

# Executor 1: SingleFilter
class SingleFilterInputs(Inputs):
    inputImage: InputImage


class SingleFilterConfigs(Configs):
    configFilterType: ConfigFilterType


class SingleFilterOutputs(Outputs):
    outputImage: OutputImage


class SingleFilterRequest(Request):
    inputs: SingleFilterInputs
    configs: SingleFilterConfigs

    class Config:
        json_schema_extra = {
            "target": "configs"
        }


class SingleFilterResponse(Response):
    outputs: SingleFilterOutputs


class SingleFilterExecutor(Config):
    name: Literal["SingleFilter"] = "SingleFilter"
    value: Union[SingleFilterRequest, SingleFilterResponse]
    type: Literal["object"] = "object"
    field: Literal["option"] = "option"

    class Config:
        title = "Single Filter"
        json_schema_extra = {
            "target": {
                "value": 0
            }
        }


# Executor 2: DualBlend
class DualBlendInputs(Inputs):
    inputImageA: InputImageA
    inputImageB: InputImageB


class DualBlendConfigs(Configs):
    configBlendType: ConfigBlendType


class DualBlendOutputs(Outputs):
    outputImageA: OutputImageA
    outputImageB: OutputImageB


class DualBlendRequest(Request):
    inputs: DualBlendInputs
    configs: DualBlendConfigs

    class Config:
        json_schema_extra = {
            "target": "configs"
        }


class DualBlendResponse(Response):
    outputs: DualBlendOutputs


class DualBlendExecutor(Config):
    name: Literal["DualBlend"] = "DualBlend"
    value: Union[DualBlendRequest, DualBlendResponse]
    type: Literal["object"] = "object"
    field: Literal["option"] = "option"

    class Config:
        title = "Dual Blend"
        json_schema_extra = {
            "target": {
                "value": 0
            }
        }


# --- Config Executor & Package Model ---

class ConfigExecutor(Config):
    name: Literal["ConfigExecutor"] = "ConfigExecutor"
    value: Union[SingleFilterExecutor, DualBlendExecutor]
    type: Literal["executor"] = "executor"
    field: Literal["dependentDropdownlist"] = "dependentDropdownlist"

    class Config:
        title = "Task"


class PackageConfigs(Configs):
    executor: ConfigExecutor


class PackageModel(Package):
    configs: PackageConfigs
    type: Literal["component"] = "component"
    name: Literal["DemoPackage"] = "DemoPackage"
