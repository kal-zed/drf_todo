from rest_framework.views import APIView
from rest_framework.response import Response
from .serializers import TodoSerializer
from . import models
from rest_framework import status

# serializer
class TodoListCreatView(APIView):
    def get(self,request):
        todo = models.Todo.objects.all()
        jsondata = TodoSerializer(todo,many=True)
        return Response(jsondata.data,status=status.HTTP_200_OK)
    def post(self,request):
        serializer = TodoSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response({"message":"Todo created successfully","data":serializer.data},status=status.HTTP_201_CREATED)
        return Response(serializer.errors,status=status.HTTP_400_BAD_REQUEST)
        