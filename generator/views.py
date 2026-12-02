from django.shortcuts import render
from django.http import HttpResponse
import secrets
import string
from generator.forms import GeneratorForm
from generator.models import Generator


# Create your views here.
def generate_password(request):
    form=GeneratorForm(request.POST or None)
    generated_password=None

    if request.method=='POST' and form.is_valid():
       length=form.cleaned_data["length"]
       alphabet=string.ascii_letters+string.digits+string.punctuation
       generated_password="".join(secrets.choice(alphabet) for _ in range(length))
       generator=form.save(commit=False)
       generator.password=generated_password
       generator.save()

    return render(request,"generator/generator.html",{
        "form":form,
        "generated_password":generated_password,
    })