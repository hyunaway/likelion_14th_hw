from django.shortcuts import render

# Create your views here.


def mainpage(request):
    context = {
        'value': '변수 -> {{변수}}',
        'attribute': '변수의 속성 -> {{변수.속성}}',
        'list': 'list의 각 index -> {{list.값의 위치}}',
        'dict': 'dict의 value값 -> {{dict.key}}'
    }
    return render(request, 'main/mainpage.html', context)


def secondpage(request):
    return render(request, 'main/secondpage.html')
