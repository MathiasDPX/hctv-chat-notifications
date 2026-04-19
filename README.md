# hackclub.tv chat notification

Receive a desktop notification when someone send a message in your channel chat

## installation

Create a `.env` file and complete it:

```env
STREAM_NAME=john-hackclub
GRANT=abcd

IGNORE_BOT=true
IGNORE_OWNER=true
```

You can find the GRANT in your channel settings under "Integrations". It's in the "Chat overlay" URL that look like this: `https://hackclub.tv/chat/stream_name?grant=private_grant`