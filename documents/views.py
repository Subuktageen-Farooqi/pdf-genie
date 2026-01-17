from django.shortcuts import render
from .forms import DocumentUploadForm
from django.core.files.storage import FileSystemStorage

# Create your views here.

def upload_document(request):
    uploaded_file = None
    saved_url = None
    saved_name = None
    if request.method == 'POST':
        form = DocumentUploadForm(request.POST, request.FILES)
        if form.is_valid():
            uploaded_file = request.FILES['file']
            
            fs = FileSystemStorage(location='media/uploads')
            saved_name = fs.save(uploaded_file.name, uploaded_file)
            saved_url = 'media/uploads/' + saved_name
            print('Saved File: ', saved_url)
    else:
        form = DocumentUploadForm()
            
    return render(request,
                  'documents/upload.html',
                  {'form': form,
                   'uploaded_file': uploaded_file,
                   'saved_url': saved_url,
                   'saved_name' : saved_name,
                   }
                )
    