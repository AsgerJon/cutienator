//  Written by dev_tooling.RitualGenerator from the records of
//  QtQuick/6.12.0/QtQuick/private/qsgsoftwarethreadedrenderloop_p.h, Qt
//  6.12.0. Changes made here are lost.
#include <QtCore/qglobal.h>
#include <QtQuick/qtquickglobal.h>
#include <QtQuick/6.12.0/QtQuick/private/qtquickglobal_p.h>
#if QT_CONFIG(thread)
#include <QtQuick/6.12.0/QtQuick/private/qtquickglobal_p.h>
#include <QtQuick/QtQuick>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQuick/6.12.0/QtQuick/private/qsgsoftwarethreadedrenderloop_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QSGSoftwareThreadedRenderLoop::WindowData::WindowData()
extern "C" Q_DECL_EXPORT
QSGSoftwareThreadedRenderLoop::WindowData *ritual_ZN29QSGSoftwareThreadedRenderLoop10WindowDataC1Ev() {
  return new QSGSoftwareThreadedRenderLoop::WindowData();
}

//  reads the data member QQuickWindow *
//      QSGSoftwareThreadedRenderLoop::WindowData::window
extern "C" Q_DECL_EXPORT
QQuickWindow *ritual_get_29QSGSoftwareThreadedRenderLoop10WindowData6window(
    QSGSoftwareThreadedRenderLoop::WindowData *self) {
  return self->window;
}

//  writes the data member QQuickWindow *
//      QSGSoftwareThreadedRenderLoop::WindowData::window
extern "C" Q_DECL_EXPORT
void ritual_set_29QSGSoftwareThreadedRenderLoop10WindowData6window(
    QSGSoftwareThreadedRenderLoop::WindowData *self,
    QQuickWindow *value) {
  self->window = value;
}

//  reads the data member QSGSoftwareRenderThread *
//      QSGSoftwareThreadedRenderLoop::WindowData::thread
extern "C" Q_DECL_EXPORT
QSGSoftwareRenderThread *ritual_get_29QSGSoftwareThreadedRenderLoop10WindowData6thread(
    QSGSoftwareThreadedRenderLoop::WindowData *self) {
  return self->thread;
}

//  writes the data member QSGSoftwareRenderThread *
//      QSGSoftwareThreadedRenderLoop::WindowData::thread
extern "C" Q_DECL_EXPORT
void ritual_set_29QSGSoftwareThreadedRenderLoop10WindowData6thread(
    QSGSoftwareThreadedRenderLoop::WindowData *self,
    QSGSoftwareRenderThread *value) {
  self->thread = value;
}

//  reads the data member uint
//      QSGSoftwareThreadedRenderLoop::WindowData::updateDuringSync
extern "C" Q_DECL_EXPORT
uint ritual_get_29QSGSoftwareThreadedRenderLoop10WindowData16updateDuringSync(
    QSGSoftwareThreadedRenderLoop::WindowData *self) {
  return self->updateDuringSync;
}

//  writes the data member uint
//      QSGSoftwareThreadedRenderLoop::WindowData::updateDuringSync
extern "C" Q_DECL_EXPORT
void ritual_set_29QSGSoftwareThreadedRenderLoop10WindowData16updateDuringSync(
    QSGSoftwareThreadedRenderLoop::WindowData *self,
    uint value) {
  self->updateDuringSync = value;
}

//  reads the data member uint
//      QSGSoftwareThreadedRenderLoop::WindowData::forceRenderPass
extern "C" Q_DECL_EXPORT
uint ritual_get_29QSGSoftwareThreadedRenderLoop10WindowData15forceRenderPass(
    QSGSoftwareThreadedRenderLoop::WindowData *self) {
  return self->forceRenderPass;
}

//  writes the data member uint
//      QSGSoftwareThreadedRenderLoop::WindowData::forceRenderPass
extern "C" Q_DECL_EXPORT
void ritual_set_29QSGSoftwareThreadedRenderLoop10WindowData15forceRenderPass(
    QSGSoftwareThreadedRenderLoop::WindowData *self,
    uint value) {
  self->forceRenderPass = value;
}

#endif  // QT_CONFIG(thread)
