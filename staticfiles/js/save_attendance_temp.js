function saveAttendanceTemp(item_temp) {
    console.log(item_temp.event_id);
    console.log(item_temp.qr_url);
    console.log(item_temp.date); 
    $.ajax({
        url: '/save-attendance-temp/',
        method: 'POST',
        data: {
            'event_id': item_temp.event_id,
            'qr_url': item_temp.qr_url,
            'date': item_temp.date,
            'csrfmiddlewaretoken': $('input[name=csrfmiddlewaretoken]').val()
        },
        success: function(response) {
            triggerAttendanceCount()
        //     if (response.status === 'success') {
        //         alert(response.message);
        //     } else if (response.status === 'exists') {
        //         alert("⚠️ " + response.message);
        //     } else {
        //         alert("❌ Error: " + response.message);
        //     }
        },
        error: function(xhr, status, error) {
            alert("Server error: " + error);
        }
    });
}
