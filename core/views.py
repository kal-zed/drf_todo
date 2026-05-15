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

class TodoDetailView(APIView):
  def get(self, request, pk):
    todo = self.get_object(pk)

    if not todo:
        return Response(
            {"error": "Todo not found"},
            status=status.HTTP_404_NOT_FOUND
        )

    serializer = TodoSerializer(todo)
    return Response(serializer.data)
  def get_object(self, pk):
        try:
            return models.Todo.objects.get(id=pk)
        except models.Todo.DoesNotExist:
            return None

  def put(self, request, pk):
        todo = self.get_object(pk)

        if not todo:
            return Response(
                {"error": "Todo not found"},
                status=status.HTTP_404_NOT_FOUND
            )

        serializer = TodoSerializer(todo, data=request.data)

        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)

        return Response(
            serializer.errors,
            status=status.HTTP_400_BAD_REQUEST
        )

  def delete(self, request, pk):
        todo = self.get_object(pk)

        if not todo:
            return Response(
                {"error": "Todo not found"},
                status=status.HTTP_404_NOT_FOUND
            )

        todo.delete()

        return Response(
            {"message": "Todo deleted successfully"},
            status=status.HTTP_204_NO_CONTENT
        )