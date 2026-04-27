from django.shortcuts import render
from .forms import CSVUploadForm
from .utils import process_csv
from .models import Result

def upload_csv(request):
    message = None
    error   = None

    if request.method == 'POST':
        form = CSVUploadForm(request.POST, request.FILES)
        if form.is_valid():
            success, msg, _ = process_csv(request.FILES['csv_file'])
            if success:
                message = msg
            else:
                error = msg
    else:
        form = CSVUploadForm()

    return render(request, 'analytics/upload.html', {
        'form': form, 'message': message, 'error': error
    })


def course_analysis(request):
    subjects = Result.objects.values_list('subject_code', flat=True).distinct()
    selected = request.GET.get('subject_code', '')
    stats    = None

    if selected:
        qs    = Result.objects.filter(subject_code=selected)
        total = qs.count()

        if total > 0:
            pass_count = qs.filter(marks__gte=40).count()
            fail_count = total - pass_count

            r40_49 = qs.filter(marks__gte=40, marks__lt=50).count()
            r50_59 = qs.filter(marks__gte=50, marks__lt=60).count()
            r60_69 = qs.filter(marks__gte=60, marks__lt=70).count()
            r70_up = qs.filter(marks__gte=70).count()

            stats = {
                'subject'     : selected,
                'total'       : total,
                'pass_count'  : pass_count,
                'fail_count'  : fail_count,
                'pass_pct'    : round(pass_count / total * 100, 2),
                'fail_pct'    : round(fail_count / total * 100, 2),
                'range_40_49' : r40_49,
                'range_50_59' : r50_59,
                'range_60_69' : r60_69,
                'range_70_up' : r70_up,
            }

    return render(request, 'analytics/course_analysis.html', {
        'subjects': subjects,
        'selected': selected,
        'stats'   : stats,
    })
