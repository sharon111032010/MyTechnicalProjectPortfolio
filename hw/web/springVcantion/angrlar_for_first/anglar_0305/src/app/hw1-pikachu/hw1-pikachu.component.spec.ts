import { ComponentFixture, TestBed } from '@angular/core/testing';

import { Hw1PikachuComponent } from './hw1-pikachu.component';

describe('Hw1PikachuComponent', () => {
  let component: Hw1PikachuComponent;
  let fixture: ComponentFixture<Hw1PikachuComponent>;

  beforeEach(() => {
    TestBed.configureTestingModule({
      declarations: [Hw1PikachuComponent]
    });
    fixture = TestBed.createComponent(Hw1PikachuComponent);
    component = fixture.componentInstance;
    fixture.detectChanges();
  });

  it('should create', () => {
    expect(component).toBeTruthy();
  });
});
