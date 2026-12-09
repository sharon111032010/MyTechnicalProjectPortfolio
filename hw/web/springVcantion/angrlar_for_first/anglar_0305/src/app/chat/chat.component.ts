import { Component, ViewChild, ElementRef, AfterViewChecked } from '@angular/core';

export interface Message {
  id: number;
  text: string;
  sender: 'user' | 'bot';
  timestamp: Date;
}

export interface ChatRoom {
  id: string;
  name: string;
  messages: Message[];
  lastMessage?: string;
  lastMessageTime?: Date;
  unreadCount: number;
}

@Component({
  selector: 'app-chat',
  templateUrl: './chat.component.html',
  styleUrls: ['./chat.component.scss']
})
export class ChatComponent implements AfterViewChecked {
  @ViewChild('messagesContainer') messagesContainer!: ElementRef;
  
  chatRooms: ChatRoom[] = [
    {
      id: 'general',
      name: '💬 一般聊天',
      messages: [
        {
          id: 1,
          text: '你好！歡迎來到一般聊天室！',
          sender: 'bot',
          timestamp: new Date()
        }
      ],
      unreadCount: 0
    },
    {
      id: 'tech',
      name: '💻 技術討論',
      messages: [
        {
          id: 1,
          text: '歡迎來到技術討論區！有什麼技術問題都可以在這裡討論。',
          sender: 'bot',
          timestamp: new Date()
        }
      ],
      unreadCount: 0
    },
    {
      id: 'random',
      name: '🎲 隨機話題',
      messages: [
        {
          id: 1,
          text: '這裡可以聊任何話題！讓我們開始有趣的對話吧！',
          sender: 'bot',
          timestamp: new Date()
        }
      ],
      unreadCount: 0
    }
  ];
  
  currentChatRoom: ChatRoom = this.chatRooms[0];
  newMessage: string = '';
  newChatRoomName: string = '';
  messageId: number = 2;
  private shouldScrollToBottom = false;
  sidebarOpen: boolean = true;

  sendMessage() {
    if (this.newMessage.trim()) {
      // 添加用戶消息到當前聊天室
      const userMessage: Message = {
        id: this.messageId++,
        text: this.newMessage,
        sender: 'user',
        timestamp: new Date()
      };
      
      this.currentChatRoom.messages.push(userMessage);
      this.updateChatRoomLastMessage(this.currentChatRoom, this.newMessage);
      
      // 標記需要滾動到底部
      this.shouldScrollToBottom = true;

      // 模擬機器人回復
      setTimeout(() => {
        const botMessage: Message = {
          id: this.messageId++,
          text: this.getBotResponse(this.newMessage),
          sender: 'bot',
          timestamp: new Date()
        };
        
        this.currentChatRoom.messages.push(botMessage);
        this.updateChatRoomLastMessage(this.currentChatRoom, botMessage.text);
        
        // 機器人回復後也需要滾動到底部
        this.shouldScrollToBottom = true;
      }, 1000);

      this.newMessage = '';
    }
  }

  private getBotResponse(userMessage: string): string {
    const responses = [
      '很有趣的想法！',
      '我明白了，謝謝你的分享。',
      '這是一個很好的問題！',
      '讓我思考一下...',
      '你說得對！',
      '我同意你的觀點。',
      '這確實值得討論。',
      '謝謝你的訊息！'
    ];
    
    return responses[Math.floor(Math.random() * responses.length)];
  }

  onKeyPress(event: KeyboardEvent) {
    if (event.key === 'Enter' && !event.shiftKey) {
      event.preventDefault();
      this.sendMessage();
    }
  }

  ngAfterViewChecked() {
    if (this.shouldScrollToBottom) {
      this.scrollToBottom();
      this.shouldScrollToBottom = false;
    }
  }

  private scrollToBottom() {
    try {
      if (this.messagesContainer) {
        this.messagesContainer.nativeElement.scrollTop = this.messagesContainer.nativeElement.scrollHeight;
      }
    } catch (err) {
      console.error('Error scrolling to bottom:', err);
    }
  }

  switchChatRoom(chatRoom: ChatRoom) {
    this.currentChatRoom = chatRoom;
    this.currentChatRoom.unreadCount = 0; // 清除未讀計數
    this.shouldScrollToBottom = true; // 切換後滾動到底部
  }

  toggleSidebar() {
    this.sidebarOpen = !this.sidebarOpen;
  }

  private updateChatRoomLastMessage(chatRoom: ChatRoom, message: string) {
    chatRoom.lastMessage = message;
    chatRoom.lastMessageTime = new Date();
    
    // 如果不是當前聊天室，增加未讀計數
    if (chatRoom.id !== this.currentChatRoom.id) {
      chatRoom.unreadCount++;
    }
  }

  get messages(): Message[] {
    return this.currentChatRoom.messages;
  }

  addNewChatRoom() {
    if (this.newChatRoomName.trim()) {
      const newRoom: ChatRoom = {
        id: `room_${Date.now()}`, // 使用時間戳作為唯一ID
        name: this.newChatRoomName.trim(),
        messages: [
          {
            id: 1,
            text: `歡迎來到「${this.newChatRoomName.trim()}」聊天室！`,
            sender: 'bot',
            timestamp: new Date()
          }
        ],
        unreadCount: 0
      };
      
      this.chatRooms.push(newRoom);
      this.newChatRoomName = ''; // 清空輸入框
      
      // 自動切換到新創建的聊天室
      this.switchChatRoom(newRoom);
    }
  }
}
