import { Component, OnInit } from '@angular/core';
import { CommonModule } from '@angular/common';
import { CatService } from '../../services/cat/cat.service';
import { ICat } from '../../models/cat.interface';

@Component({
  selector: 'app-cat-list',
  standalone: true,
  imports: [CommonModule],
  templateUrl: './cat-list.component.html',
  styleUrls: ['./cat-list.component.scss']
})
export class CatListComponent implements OnInit {
  cats: ICat[] = [];

  constructor(private catService: CatService) {}
  ngOnInit() {
    this.catService.getCats().subscribe({
      next: (data) => {
        this.cats = data;
      },
      error: (err) => console.error('Ошибка при загрузке питомцев:', err)
    });
  }
}
