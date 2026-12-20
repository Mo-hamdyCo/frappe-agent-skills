# DocTypes: Utilities
(`*` = mandatory, `→` = Link/Table target)

## Portal User [istable]
user:Link→User*

## Rename Tool [issingle]
select_doctype:Link→DocType, file_to_rename:Attach

## SMS Log
autoname=SYS-SMS-.#####
sender_name:Data, sent_on:Date, message:Small Text, no_of_requested_sms:Int, requested_numbers:Code, no_of_sent_sms:Int, sent_to:Code

## Video
autoname=field:title
title:Data*, provider:Select(YouTube|Vimeo)*, url:Data*, publish_date:Date, duration:Duration, description:Text Editor*, like_count:Float, view_count:Float, dislike_count:Float, comment_count:Float, image:Attach Image, youtube_video_id:Data

## Video Settings [issingle]
enable_youtube_tracking:Check, api_key:Data, frequency:Select(30 mins|1 hr|6 hrs|Daily)
