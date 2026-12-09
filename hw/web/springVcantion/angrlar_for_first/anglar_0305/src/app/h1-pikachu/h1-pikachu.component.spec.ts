import { ComponentFixture, TestBed } from '@angular/core/testing';

import { H1PikachuComponent } from './h1-pikachu.component';

describe('H1PikachuComponent', () => {
  let component: H1PikachuComponent;
  let fixture: ComponentFixture<H1PikachuComponent>;

  beforeEach(() => {
    TestBed.configureTestingModule({
      declarations: [H1PikachuComponent]
    });
    fixture = TestBed.createComponent(H1PikachuComponent);
    component = fixture.componentInstance;
    fixture.detectChanges();
  });

  it('should create', () => {
    expect(component).toBeTruthy();
  });
});
