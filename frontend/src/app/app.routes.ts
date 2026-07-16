import { Routes } from '@angular/router';
import { LoginComponent } from './components/login/login.component';
import { CatListComponent } from './components/cat-list/cat-list.component';
import { ChatComponent } from './components/chat/chat.component';

export const routes: Routes = [
  { path: '', redirectTo: '/login', pathMatch: 'full' },
  { path: 'login', component: LoginComponent },
  { path: 'cats', component: CatListComponent },
  { path: 'chat', component: ChatComponent },
  { path: '**', redirectTo: '/login' }
];
