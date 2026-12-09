import { Component, OnInit } from '@angular/core';
import { FormGroup, FormControl } from '@angular/forms';
import { UserService, IUserItem } from '../user.service';

@Component({
  selector: 'app-demo0708',
  templateUrl: './demo0708.component.html',
  styleUrls: ['./demo0708.component.scss']
})
export class Demo0708Component implements OnInit {
  userForm: FormGroup;
  searchFormCtrl: FormControl;
  users: IUserItem[] = [];
  filteredUsers: IUserItem[] = [];
  isEditMode: boolean = false;
  editingUserId: number | null = null;
  ppp="";

  constructor(private userService: UserService) {
    this.userForm = new FormGroup({
      userName: new FormControl(''),
      userAccount: new FormControl(''),
      userGender: new FormControl('')
    });
    this.searchFormCtrl = new FormControl('');
  }

  ngOnInit(): void {
    this.getUserList();
  }

  getUserList() {
    this.userService.getUserList().subscribe(res => {
      this.users = res.data;
      this.filteredUsers = this.users;
    });
  }

  createUser() {
    const newUser = this.userForm.value;
    this.userService.createUser(newUser).subscribe(res => {
      this.users.push(res.data);
      this.filteredUsers = this.users;
      this.userForm.reset();
    });
  }

  editUser(user: IUserItem) {
    this.isEditMode = true;
    this.editingUserId = user.userId;
    this.userForm.patchValue({
      userName: user.userName,
      userAccount: user.userAccount,
      userGender: user.userGender
    });
  }

  updateUser() {
    if (this.editingUserId !== null) {
      const updatedUser = this.userForm.value;
      this.userService.updateUser(this.editingUserId, updatedUser).subscribe(res => {
        const index = this.users.findIndex(user => user.userId === this.editingUserId);
        const updatedUserData: IUserItem = {
          ...res.data,
          createTime: this.users[index].createTime  
        };
        this.users[index] = updatedUserData;
        this.filteredUsers = this.users;
        this.userForm.reset();
        this.isEditMode = false;
        this.editingUserId = null;
      });
    }
  }

  deleteUser(userId: number) {
    this.userService.deleteUser(userId).subscribe(() => {
      this.users = this.users.filter(user => user.userId !== userId);
      this.filteredUsers = this.users;
    });
  }

  onSearch() {
    const searchTerm = this.searchFormCtrl.value?.toLowerCase() || '';
    this.filteredUsers = this.users.filter(user => {
      const userName = user.userName?.toLowerCase() || '';
      const userAccount = user.userAccount?.toLowerCase() || '';
      const userGender = user.userGender?.toLowerCase() || '';
      return userName.includes(searchTerm) || userAccount.includes(searchTerm) || userGender.includes(searchTerm);
    });
  }
}