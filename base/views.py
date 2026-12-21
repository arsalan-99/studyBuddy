from django.shortcuts import render, redirect
from django.contrib.auth import authenticate, login, logout
from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.core.exceptions import PermissionDenied
from django.http import HttpResponse
from .models import Room, Message, Topic
from django.db.models import Q
from .forms import RoomForm
from django.contrib.auth.forms import UserCreationForm
from django.shortcuts import get_object_or_404

def home(request):
    q = request.GET.get('q', '')
    rooms = Room.objects.select_related('host', 'topic').filter(
        Q(topic__name__icontains=q) |
        Q(name__icontains=q) |
        Q(description__icontains=q)
    )
    context = {'rooms': rooms, 'q': q}
    return render(request, 'base/home.html', context)

def room(request, pk):
    room = get_object_or_404(Room, id=pk)
    if request.method=="POST":
        if not request.user.is_authenticated:
            return redirect('login')
        body = request.POST.get('body', '').strip()
        if body:
            Message.objects.create(
                user=request.user,
                room=room,
                body=body
            )
        return redirect('room', pk=room.id)
    room_messages = room.message_set.select_related('user').all().order_by('-created')
    context = {'room': room, 'room_messages': room_messages}
    return render(request, 'base/room.html', context)

@login_required(login_url='login')
def createRoom(request):
    form = RoomForm()
    if request.method == 'POST':
        form = RoomForm(request.POST)
        if form.is_valid():
            topic, _ = Topic.objects.get_or_create(name=form.cleaned_data['topic'].strip())
            room = form.save(commit=False)
            room.host = request.user
            room.topic = topic
            room.save()
            return redirect('home')
    context = {'form': form}
    return render(request, 'base/room_form.html', context)

@login_required(login_url='login')
def updateRoom(request, pk):
    room = get_object_or_404(Room, id=pk)
    if request.user != room.host:
        raise PermissionDenied
    form = RoomForm(instance=room, initial={'topic': room.topic.name if room.topic else ''})
    if request.method == 'POST':
        form = RoomForm(request.POST, instance=room)
        if form.is_valid():
            topic, _ = Topic.objects.get_or_create(name=form.cleaned_data['topic'].strip())
            updated_room = form.save(commit=False)
            updated_room.topic = topic
            updated_room.save()
            return redirect('home')
    context = {'form':form}
    return render(request, 'base/room_form.html', context)

@login_required(login_url='login')
def deleteRoom(request, pk):
    room = get_object_or_404(Room, id=pk)
    if request.user != room.host:
        raise PermissionDenied
    if request.method == 'POST':
        room.delete()
        return redirect('home')
    return render(request, 'base/delete.html', {'obj':room})

def loginPage(request):
    if request.user.is_authenticated:
        return redirect('home')
    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')
        user = authenticate(request, username=username, password=password)
        if user is not None:
            login(request, user)
            return redirect('home')
        else:
            messages.error(request, "Invalid username or password.")
    return render(request, 'base/login_register.html')

def logoutUser(request):
    logout(request)
    return redirect('home')

def registerPage(request):
    if request.user.is_authenticated:
        return redirect('home')
    form = UserCreationForm()
    if request.method=="POST":
        form = UserCreationForm(request.POST)
        if form.is_valid():
            user=form.save()
            login(request, user)
            return redirect('home')
    return render(request, 'base/login_register.html', {'form':form, 'page':'register'})

@login_required(login_url='login')
def deleteMessage(request, pk):
    message = get_object_or_404(Message, id=pk)
    if request.user != message.user:
        raise PermissionDenied
    if request.method == 'POST':
        room_id = message.room.id
        message.delete()
        return redirect('room', pk=room_id)
    return render(request, 'base/delete.html', {'obj': message})