import { HttpClient } from '@angular/common/http';
import { Injectable } from '@angular/core';

@Injectable({
  providedIn: 'root'
})
export class UserService {
  private baseUrl = 'http://localhost:3000';
  
  constructor(private http: HttpClient) { }
  
  createUser(params: ICreateUserReq) {
    return this.http.post<IApiRes<ICreateUserRes>>(this.baseUrl + '/users', params);
  }
  
  getUserList() {
    return this.http.get<IApiRes<IUserItem[]>>(this.baseUrl + '/users');
  }
  
  updateUser(userId: number, params: ICreateUserReq) {
    return this.http.put<IApiRes<IUpdateUserRes>>(this.baseUrl + `/users/${userId}`, params);
  }
  
  deleteUser(userId: number) {
    return this.http.delete(this.baseUrl + `/users/${userId}`);
  }
}

export interface ICreateUserReq {
  userName: string;
  userAccount: string;
  userGender: string;
}

export interface IApiRes<T> {
  isSuccess: boolean;
  msg: string;
  data: T;
}

export interface ICreateUserRes {
  userId: number;
  userName: string;
  userAccount: string;
  userGender: string;
  createTime: string;
}

export interface IUpdateUserRes {
  userId: number;
  userName: string;
  userAccount: string;
  userGender: string;
  updateTime: string;
  createTime: string;  
}

export interface IUserItem {
  userId: number;
  userName: string;
  userAccount: string;
  userGender: string;
  createTime: string;
}
