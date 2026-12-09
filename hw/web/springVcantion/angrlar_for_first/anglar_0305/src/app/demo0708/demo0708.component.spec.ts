import { ComponentFixture, TestBed } from '@angular/core/testing';

import { Demo0708Component } from './demo0708.component';

describe('Demo0708Component', () => {
  let component: Demo0708Component;
  let fixture: ComponentFixture<Demo0708Component>;

  beforeEach(() => {
    TestBed.configureTestingModule({
      declarations: [Demo0708Component]
    });
    fixture = TestBed.createComponent(Demo0708Component);
    component = fixture.componentInstance;
    fixture.detectChanges();
  });

  it('should create', () => {
    expect(component).toBeTruthy();
  });
});
