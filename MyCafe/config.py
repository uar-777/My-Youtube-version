from django.shortcuts import redirect
from django.urls import reverse
from django.views.generic.edit import BaseUpdateView

from .forms import CommentForm
from .models import Comment


class OwnewComment(BaseUpdateView):
    def post(self, request, *args, **kwargs):
        try:
            comment = Comment.objects.get(pk=self.kwargs['pk'])
            return super(OwnewComment, self).post(request, *args, **kwargs)
        except:
            return redirect('main')

    def get_success_url(self):
        return reverse('main')

    def form_valid(self, form):
        comment = Comment.objects.get(pk=self.kwargs['pk'])
        if comment.author == self.request.user:
            return super(OwnewComment, self).form_valid(form)
        return redirect('main')

def comment_delete(request, pk):
    if request.user.is_authenticated:
        if Comment.objects.filter(pk=pk).exists():
            comment = Comment.objects.get(pk=pk)
            if comment.author == request.user:
                comment.delete()
            return redirect('main')
        else:
            return redirect('main')
    else:
        return redirect('login')
