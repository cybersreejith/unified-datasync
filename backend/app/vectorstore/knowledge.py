SCHEMA_DOCS = [
    "AUTHE1.0 schema: keys uid (string), name (string), mail (email), active (boolean).",
    "AUTHE2.0 schema: keys id (string), full_name (string), email (email), status (string: enabled|disabled).",
    "AUTHENG schema: keys userId (string), displayName (string), emails (array of string), isDisabled (boolean).",
    "Mapping guidance AUTHE1.0 -> AUTHE2.0: uid->id, name->full_name, mail->email, active->status(enabled/disabled).",
    "Mapping guidance AUTHE1.0 -> AUTHENG: uid->userId, name->displayName, mail->[emails], active->!isDisabled.",
    "Mapping guidance AUTHE2.0 -> AUTHE1.0: id->uid, full_name->name, email->mail, status->active (enabled=>true).",
    "Mapping guidance AUTHE2.0 -> AUTHENG: id->userId, full_name->displayName, email->[emails], status->!isDisabled.",
    "Mapping guidance AUTHENG -> AUTHE1.0: userId->uid, displayName->name, emails[0]->mail, !isDisabled->active.",
    "Mapping guidance AUTHENG -> AUTHE2.0: userId->id, displayName->full_name, emails[0]->email, !isDisabled->status(enabled).",
]
