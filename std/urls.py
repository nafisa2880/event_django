from django.urls import path
from . import views

urlpatterns = [
    path("std_add/",views.add, name="std_add"),
    path("std_edit/",views.edit, name="std_edit"),
    path("std_search/",views.std_search, name="std_search"),
    path("std_show/",views.std_show, name="std_show"),
    path("attendance/",views.attendance, name="attendance"),
    path("attendance_new/",views.attendance_new, name="attendance_new"),
    path("attendance-count/",views.attendance_count, name="attendance_count"),
    path('save-attendance/', views.save_attendance, name='save_attendance'),
    path('save-attendance-temp/', views.save_attendance_temp, name='save_attendance_temp'),
    path('event_participant_list/', views.event_participant_list, name='event_participant_list'),
    path('event_participant_list_for_left/', views.event_participant_list_for_left, name='event_participant_list_for_left'),
    path("hello/",views.hello, name="hello"),
    path("branches/",views.branches, name="branches"),    
    path("tag_with_event/",views.tag_with_event, name="tag_with_event"),
    path("load-event-tag/",views.load_event_tag, name="ajax-load-event-tag"),

    # load events
    path("get-events/", views.get_events, name="get_events"),
    path("get-events-schedule/", views.get_events_schedule, name="get_events_schedule"),

    # tag participant to event
    path("event-schedule/", views.event_schedule, name="event_schedule"),
    path("save-event-schedule/", views.save_event_schedule, name="save_event_schedule"),
    path("tag-participant-to-event-show/",views.tag_participant_to_event_show, name="tag_participant_to_event_show"),
    path("tag-participant-to-event-show-left/",views.tag_participant_to_event_show_left, name="tag_participant_to_event_show_left"),
    path("tag-participant-to-event-show-right/",views.tag_participant_to_event_show_right, name="tag_participant_to_event_show_right"),
    path("tag-participant-to-event/",views.tag_participant_to_event, name="tag_participant_to_event"),
    path("tag-participant-remove/",views.tag_participant_remove, name="tag_participant_remove"),    
    path("save-from-list/",views.save_from_list, name="save_from_list"),    
    path('attendance/report/', views.attendance_report, name='attendance_report'),
#     path('',views.staff_list_get_image,name='staff_list_get_image'),
#     path('staff-search/', views.staff_search, name="staff_search"),
]