//  Written by dev_tooling.RitualGenerator from the records of
//  QtMultimediaWidgets/6.12.0/QtMultimediaWidgets/private/qvideowidget_p.h,
//  Qt 6.12.0. Changes made here are lost.
#include <QtCore/private/qglobal_p.h>
#include <QtMultimediaWidgets/qvideowidget.h>
#include <QtMultimediaWidgets/QtMultimediaWidgets>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtMultimediaWidgets/private/qvideowidget_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QVideoWidget *QVideoWidgetPrivate::q_func()
extern "C" Q_DECL_EXPORT
QVideoWidget *ritual_ZN19QVideoWidgetPrivate6q_funcEv(
    QVideoWidgetPrivate *self) {
  return self->q_func();
}

//  const QVideoWidget *QVideoWidgetPrivate::q_func() const
extern "C" Q_DECL_EXPORT
const QVideoWidget *ritual_ZNK19QVideoWidgetPrivate6q_funcEv(
    const QVideoWidgetPrivate *self) {
  return self->q_func();
}

//  QVideoWidgetPrivate::~QVideoWidgetPrivate()
extern "C" Q_DECL_EXPORT
void ritual_ZN19QVideoWidgetPrivateD1Ev(QVideoWidgetPrivate *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtCore/qpoint.h>

//  QVideoWidgetPrivate::QVideoWidgetPrivate()
extern "C" Q_DECL_EXPORT
QVideoWidgetPrivate *ritual_ZN19QVideoWidgetPrivateC1Ev() {
  return new QVideoWidgetPrivate();
}

//  QVideoWidgetPrivate::QVideoWidgetPrivate(const QVideoWidgetPrivate
//      &other)
extern "C" Q_DECL_EXPORT
QVideoWidgetPrivate *ritual_ZN19QVideoWidgetPrivateC1ERKS_(
    const QVideoWidgetPrivate *other) {
  return new QVideoWidgetPrivate(*other);
}

//  reads the data member QVideoWidget * QVideoWidgetPrivate::q_ptr
extern "C" Q_DECL_EXPORT
QVideoWidget *ritual_get_19QVideoWidgetPrivate5q_ptr(
    QVideoWidgetPrivate *self) {
  return self->q_ptr;
}

//  writes the data member QVideoWidget * QVideoWidgetPrivate::q_ptr
extern "C" Q_DECL_EXPORT
void ritual_set_19QVideoWidgetPrivate5q_ptr(
    QVideoWidgetPrivate *self,
    QVideoWidget *value) {
  self->q_ptr = value;
}

//  reads the data member Qt::WindowFlags
//      QVideoWidgetPrivate::nonFullScreenFlags
extern "C" Q_DECL_EXPORT
int ritual_get_19QVideoWidgetPrivate18nonFullScreenFlags(
    QVideoWidgetPrivate *self) {
  return static_cast<int>(self->nonFullScreenFlags.toInt());
}

//  writes the data member Qt::WindowFlags
//      QVideoWidgetPrivate::nonFullScreenFlags
extern "C" Q_DECL_EXPORT
void ritual_set_19QVideoWidgetPrivate18nonFullScreenFlags(
    QVideoWidgetPrivate *self,
    int value) {
  self->nonFullScreenFlags = QFlags<Qt::WindowType>::fromInt(value);
}

//  reads the data member bool QVideoWidgetPrivate::wasFullScreen
extern "C" Q_DECL_EXPORT
bool ritual_get_19QVideoWidgetPrivate13wasFullScreen(
    QVideoWidgetPrivate *self) {
  return self->wasFullScreen;
}

//  writes the data member bool QVideoWidgetPrivate::wasFullScreen
extern "C" Q_DECL_EXPORT
void ritual_set_19QVideoWidgetPrivate13wasFullScreen(
    QVideoWidgetPrivate *self,
    bool value) {
  self->wasFullScreen = value;
}

//  reads the data member QPoint QVideoWidgetPrivate::nonFullscreenPos
extern "C" Q_DECL_EXPORT
QPoint *ritual_get_19QVideoWidgetPrivate16nonFullscreenPos(
    QVideoWidgetPrivate *self) {
  return &self->nonFullscreenPos;
}

//  writes the data member QPoint QVideoWidgetPrivate::nonFullscreenPos
extern "C" Q_DECL_EXPORT
void ritual_set_19QVideoWidgetPrivate16nonFullscreenPos(
    QVideoWidgetPrivate *self,
    const QPoint *value) {
  self->nonFullscreenPos = *value;
}

//  reads the data member QVideoWindow * QVideoWidgetPrivate::videoWindow
extern "C" Q_DECL_EXPORT
QVideoWindow *ritual_get_19QVideoWidgetPrivate11videoWindow(
    QVideoWidgetPrivate *self) {
  return self->videoWindow;
}

//  writes the data member QVideoWindow * QVideoWidgetPrivate::videoWindow
extern "C" Q_DECL_EXPORT
void ritual_set_19QVideoWidgetPrivate11videoWindow(
    QVideoWidgetPrivate *self,
    QVideoWindow *value) {
  self->videoWindow = value;
}

//  reads the data member QVideoSink * QVideoWidgetPrivate::fakeVideoSink
extern "C" Q_DECL_EXPORT
QVideoSink *ritual_get_19QVideoWidgetPrivate13fakeVideoSink(
    QVideoWidgetPrivate *self) {
  return self->fakeVideoSink;
}

//  writes the data member QVideoSink * QVideoWidgetPrivate::fakeVideoSink
extern "C" Q_DECL_EXPORT
void ritual_set_19QVideoWidgetPrivate13fakeVideoSink(
    QVideoWidgetPrivate *self,
    QVideoSink *value) {
  self->fakeVideoSink = value;
}

//  reads the data member QWidget * QVideoWidgetPrivate::windowContainer
extern "C" Q_DECL_EXPORT
QWidget *ritual_get_19QVideoWidgetPrivate15windowContainer(
    QVideoWidgetPrivate *self) {
  return self->windowContainer;
}

//  writes the data member QWidget * QVideoWidgetPrivate::windowContainer
extern "C" Q_DECL_EXPORT
void ritual_set_19QVideoWidgetPrivate15windowContainer(
    QVideoWidgetPrivate *self,
    QWidget *value) {
  self->windowContainer = value;
}

//  reads the data member bool QVideoWidgetPrivate::isEglfs
extern "C" Q_DECL_EXPORT
bool ritual_get_19QVideoWidgetPrivate7isEglfs(QVideoWidgetPrivate *self) {
  return self->isEglfs;
}

//  writes the data member bool QVideoWidgetPrivate::isEglfs
extern "C" Q_DECL_EXPORT
void ritual_set_19QVideoWidgetPrivate7isEglfs(
    QVideoWidgetPrivate *self,
    bool value) {
  self->isEglfs = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QVideoWidgetPrivate, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QVideoWidgetPrivate() {
  return new QMetaType(QMetaType::fromType<QVideoWidgetPrivate>());
}
