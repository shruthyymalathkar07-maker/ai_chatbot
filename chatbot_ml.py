def get_response(user_text):
    text = user_text.lower()

    # ADMISSION PROCESS / ONLINE APPLICATION
    if any(k in text for k in ["admission process", "online form", "apply online", "application form"]):
        return (
            "📄 <b>Admission Process:</b><br>"
            "• Visit the official DCE website<br>"
            "• Fill the online admission form<br>"
            "• Upload required documents<br>"
            "• Submit the application<br>"
            "• Admission team will review your application<br><br>"

            "🔗 <b>Online Application Form:</b><br>"
            "<a href='https://www.dce.edu.in/registration.html' target='_blank' "
            "style='color:#4FC3F7; font-weight:bold;'>"
            "Click here to apply online</a><br><br>"

            "📞 <b>Admin Office Contact:</b><br>"
            "+91 44 2715 1234"
        )

    # HOSTEL
    elif "hostel" in text:
        return (
            "🏠 <b>Hostel Facilities:</b><br>"
            "• Separate hostel for boys<br>"
            "• Separate hostel for girls<br>"
            "• Safe and secure campus<br>"
            "• Mess facility available<br>"
            "• 24/7 water supply<br>"
            "• 24/7 electricity<br>"
            "• Warden supervision available"
        )

    # DOCUMENTS
    elif "document" in text or "certificate" in text:
        return (
            "📄 <b>Documents Required:</b><br>"
            "• 10th Marksheet<br>"
            "• 12th Marksheet<br>"
            "• Transfer Certificate (TC)<br>"
            "• Community Certificate (if applicable)<br>"
            "• Aadhaar Card<br>"
            "• Passport size photographs"
        )

    # FEES
    elif "fee" in text:
        return (
            "💰 <b>Fees Information:</b><br>"
            "• Fees vary by department<br>"
            "• Government quota fees available<br>"
            "• Management quota fees available<br>"
            "• Contact admin office for exact details<br>"
            "• Phone: +91 44 2715 1234"
        )

    # PLACEMENTS
    elif "placement" in text or "job" in text:
        return (
            "🎯 <b>Placement Details:</b><br>"
            "• Dedicated Placement & Training Cell<br>"
            "• Regular placement training programs<br>"
            "• Aptitude training sessions<br>"
            "• Technical skill development training<br>"
            "• Soft skills & communication training<br>"
            "• IT sector companies visit<br>"
            "• Core sector companies visit<br>"
            "• Service sector companies visit<br>"
            "• Internship opportunities provided"
        )

    # TRANSPORT
    elif "transport" in text or "bus" in text:
        return (
            "🚌 <b>Transport Facilities:</b><br>"
            "• College bus facility available<br>"
            "• Covers Chennai city<br>"
            "• Covers surrounding districts<br>"
            "• Safe and punctual transport<br>"
            "• Separate transport fees applicable"
        )

    else:
        return "😥 Sorry, konjam detail-aa sollunga."