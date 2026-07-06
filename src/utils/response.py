from sdks.novavision.src.helper.package import PackageHelper

from components.DemoPackage.src.models.PackageModel import (
    PackageModel,
    PackageConfigs,
    ConfigExecutor,

    SingleFilterExecutor,
    SingleFilterResponse,
    SingleFilterOutputs,
    OutputImage,

    DualBlendExecutor,
    DualBlendResponse,
    DualBlendOutputs,
    OutputImageA,
    OutputImageB,
)


def build_response(context):
    output_image = OutputImage(value=context.image)

    outputs = SingleFilterOutputs(
        outputImage=output_image
    )

    response = SingleFilterResponse(
        outputs=outputs
    )

    selected_executor = SingleFilterExecutor(
        value=response
    )

    executor = ConfigExecutor(
        value=selected_executor
    )

    package_configs = PackageConfigs(
        executor=executor
    )

    package = PackageHelper(
        packageModel=PackageModel,
        packageConfigs=package_configs
    )

    return package.build_model(context)


def build_dual_response(context):
    output_image_a = OutputImageA(value=context.output_a)
    output_image_b = OutputImageB(value=context.output_b)

    outputs = DualBlendOutputs(
        outputImageA=output_image_a,
        outputImageB=output_image_b
    )

    response = DualBlendResponse(
        outputs=outputs
    )

    selected_executor = DualBlendExecutor(
        value=response
    )

    executor = ConfigExecutor(
        value=selected_executor
    )

    package_configs = PackageConfigs(
        executor=executor
    )

    package = PackageHelper(
        packageModel=PackageModel,
        packageConfigs=package_configs
    )

    return package.build_model(context)