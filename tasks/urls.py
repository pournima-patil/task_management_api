from django.urls import path
#from .views import HelloAPIView
#from .views import TaskListCreateAPIView
#from .views import TaskListAPIView,TaskDetailListAPIView,
from .views import TaskListCreateAPIView,TaskRetrieveUpdateDestroyAPIView

urlpatterns = [
    #path("", HelloAPIView.as_view()),
    #path("tasks/", TaskListAPIView.as_view()),
    #path("tasks/<int:pk>/", TaskDetailListAPIView.as_view()),

    #path('', TaskListCreateAPIView.as_view(), name='task-list'),
    path("tasks/", TaskListCreateAPIView.as_view(), name="task-list"),
    path("tasks/<int:pk>/", TaskRetrieveUpdateDestroyAPIView.as_view(), name="task-detail"),
]
