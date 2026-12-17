
from django.shortcuts import render, redirect, get_object_or_404
from .models import Member


# Dashboard
def dashboard(request):
    total_members = Member.objects.count()

    basic_members = Member.objects.filter(
        membership_type='Basic'
    ).count()

    standard_members = Member.objects.filter(
        membership_type='Standard'
    ).count()

    premium_members = Member.objects.filter(
        membership_type='Premium'
    ).count()

    context = {
        'total_members': total_members,
        'basic_members': basic_members,
        'standard_members': standard_members,
        'premium_members': premium_members,
    }

    return render(request, 'members/dashboard.html', context)


# Display all members with search
def member_list(request):
    query = request.GET.get('search', '').strip()

    members = Member.objects.all().order_by('-id')

    if query:
        members = members.filter(
            name__icontains=query
        ) | members.filter(
            city__icontains=query
        ) | members.filter(
            email__icontains=query
        )

    context = {
        'members': members,
        'query': query,
    }

    return render(request, 'members/member_list.html', context)


# Add member
def add_member(request):
    if request.method == 'POST':
        Member.objects.create(
            name=request.POST.get('name'),
            age=request.POST.get('age'),
            city=request.POST.get('city'),
            phone=request.POST.get('phone'),
            email=request.POST.get('email'),
            membership_type=request.POST.get('membership_type'),
            personal_trainer=request.POST.get('personal_trainer') == 'yes'
        )

        return redirect('member_list')

    return render(request, 'members/member_form.html')


# Edit member
def edit_member(request, id):
    member = get_object_or_404(Member, id=id)

    if request.method == 'POST':
        member.name = request.POST.get('name')
        member.age = request.POST.get('age')
        member.city = request.POST.get('city')
        member.phone = request.POST.get('phone')
        member.email = request.POST.get('email')
        member.membership_type = request.POST.get('membership_type')
        member.personal_trainer = (
            request.POST.get('personal_trainer') == 'yes'
        )

        member.save()

        return redirect('member_list')

    return render(
        request,
        'members/member_form.html',
        {'member': member}
    )


# Delete member
def delete_member(request, id):
    member = get_object_or_404(Member, id=id)

    if request.method == 'POST':
        member.delete()
        return redirect('member_list')

    return render(
        request,
        'members/member_confirm.html',
        {'member': member}
    )
