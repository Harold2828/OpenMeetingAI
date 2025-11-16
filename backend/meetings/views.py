from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status

from .transcriber import transcribe_audio_file

class TranscribeView(APIView):
    def post(self, request, *args, **kwargs):
        audio_file = request.FILES.get("audio")

        if not audio_file:
            return Response(
                {"detail": "Missing 'audio' file."},
                status=status.HTTP_400_BAD_REQUEST,
            )

        try:
            transcript = transcribe_audio_file(audio_file)
        except Exception as e:
            return Response(
                {"detail": "Transcription error", "error": str(e)},
                status=status.HTTP_500_INTERNAL_SERVER_ERROR,
            )

        return Response(
            {
                "transcript": transcript,
                "filename": audio_file.name,
                "size_bytes": audio_file.size,
            },
            status=status.HTTP_200_OK,
        )
