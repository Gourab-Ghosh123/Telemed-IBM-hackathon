import json
import uuid
from channels.generic.websocket import AsyncWebsocketConsumer
from channels.db import database_sync_to_async
from .models import Consultation


class VideoCallConsumer(AsyncWebsocketConsumer):
    async def connect(self):
        self.room_name = self.scope['url_route']['kwargs']['room_name']
        self.room_group_name = f'video_call_{self.room_name}'

        print(f"🔌 CONNECTING to room: {self.room_name}, group: {self.room_group_name}")

        # Join room group
        await self.channel_layer.group_add(
            self.room_group_name,
            self.channel_name
        )

        await self.accept()
        print(f"✅ CONNECTED: {self.room_name}")

        # Send connection confirmation
        await self.send(text_data=json.dumps({
            'type': 'connection_established',
            'room_name': self.room_name,
            'message': 'Connected to video call room'
        }))

    async def disconnect(self, close_code):
        print(f"🔌 DISCONNECTING from room: {self.room_name}, code: {close_code}")
        
        # Leave room group
        await self.channel_layer.group_discard(
            self.room_group_name,
            self.channel_name
        )

        # Notify others
        await self.channel_layer.group_send(
            self.room_group_name,
            {
                'type': 'user_left',
                'message': 'A user has left the call'
            }
        )

    async def receive(self, text_data):
        print(f"📨 RECEIVED message in room {self.room_name}: {text_data[:100]}...")
        
        try:
            data = json.loads(text_data)
            message_type = data.get('type')
            
            print(f"📦 Processing message type: {message_type}")

            if message_type == 'ping':
                # Handle ping/pong for keep-alive
                print(f"🏓 PING received from {self.channel_name}")
                await self.send(text_data=json.dumps({
                    'type': 'pong',
                    'timestamp': data.get('timestamp'),
                    'message': 'pong'
                }))
                return

            elif message_type == 'offer':
                print(f"📤 Forwarding OFFER in room {self.room_name}")
                await self.channel_layer.group_send(
                    self.room_group_name,
                    {
                        'type': 'forward_offer',
                        'offer': data['offer'],
                        'sender': self.channel_name
                    }
                )

            elif message_type == 'answer':
                print(f"📤 Forwarding ANSWER in room {self.room_name}")
                await self.channel_layer.group_send(
                    self.room_group_name,
                    {
                        'type': 'forward_answer',
                        'answer': data['answer'],
                        'sender': self.channel_name
                    }
                )

            elif message_type == 'ice_candidate':
                print(f"📤 Forwarding ICE candidate in room {self.room_name}")
                await self.channel_layer.group_send(
                    self.room_group_name,
                    {
                        'type': 'forward_ice',
                        'ice_candidate': data['ice_candidate'],
                        'sender': self.channel_name
                    }
                )

            elif message_type == 'toggle_media':
                print(f"📤 Media update in room {self.room_name}")
                await self.channel_layer.group_send(
                    self.room_group_name,
                    {
                        'type': 'media_update',
                        'user': data['user'],
                        'media_type': data['media_type'],
                        'status': data['status']
                    }
                )
            
            elif message_type == 'user_left':
                print(f"👋 User left notification in room {self.room_name}")
                await self.channel_layer.group_send(
                    self.room_group_name,
                    {
                        'type': 'user_left',
                        'message': 'User has left the call'
                    }
                )
            
            elif message_type == 'test_ping':
                print(f"🧪 Test ping received")
                await self.send(text_data=json.dumps({
                    'type': 'test_pong',
                    'message': 'Server is alive!'
                }))
                
            else:
                print(f"❓ Unknown message type: {message_type}")
                await self.send(text_data=json.dumps({
                    'type': 'error',
                    'message': f'Unknown message type: {message_type}'
                }))
                
        except json.JSONDecodeError as e:
            print(f"❌ JSON decode error: {e}")
            await self.send(text_data=json.dumps({
                'type': 'error',
                'message': 'Invalid JSON format'
            }))
        except Exception as e:
            print(f"❌ Error processing message: {e}")
            await self.send(text_data=json.dumps({
                'type': 'error',
                'message': str(e)
            }))

    async def forward_offer(self, event):
        # Send offer to everyone except sender
        if self.channel_name != event['sender']:
            await self.send(text_data=json.dumps({
                'type': 'offer',
                'offer': event['offer']
            }))

    async def forward_answer(self, event):
        # Send answer to everyone except sender
        if self.channel_name != event['sender']:
            await self.send(text_data=json.dumps({
                'type': 'answer',
                'answer': event['answer']
            }))

    async def forward_ice(self, event):
        # Send ICE candidate to everyone except sender
        if self.channel_name != event['sender']:
            await self.send(text_data=json.dumps({
                'type': 'ice_candidate',
                'ice_candidate': event['ice_candidate']
            }))

    async def media_update(self, event):
        # Send media update to all users
        await self.send(text_data=json.dumps({
            'type': 'media_update',
            'user': event['user'],
            'media_type': event['media_type'],
            'status': event['status']
        }))

    async def user_left(self, event):
        print(f"👋 User left in room {self.room_name}")
        await self.send(text_data=json.dumps({
            'type': 'user_left',
            'message': event['message']
        }))