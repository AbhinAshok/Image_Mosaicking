import base64, cv2
from rest_framework.decorators import api_view, parser_classes
from rest_framework.parsers import MultiPartParser
from rest_framework.response import Response
from .utils import bytes_to_image, stitch_images_sift

@api_view(["POST"])
@parser_classes([MultiPartParser])
def stitch_view(request):
    files = request.FILES.getlist("images")
    imgs = [bytes_to_image(f) for f in files]
    pano = stitch_images_sift(imgs)
    _, buf = cv2.imencode(".png", pano)
    b64 = base64.b64encode(buf).decode()
    return Response({"image_base64": "data:image/png;base64," + b64})
