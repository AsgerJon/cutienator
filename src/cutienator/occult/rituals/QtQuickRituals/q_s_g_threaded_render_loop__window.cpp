//  Written by dev_tooling.RitualGenerator from the records of
//  QtQuick/6.12.0/QtQuick/private/qsgthreadedrenderloop_p.h, Qt 6.12.0.
//  Changes made here are lost.
#include <QtCore/qglobal.h>
#include <QtQuick/qtquickglobal.h>
#include <QtQuick/private/qtquickglobal_p.h>
#if QT_CONFIG(thread)
#include <QtQuick/private/qtquickglobal_p.h>
#include <QtQuick/QtQuick>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQuick/private/qsgthreadedrenderloop_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtGui/qsurfaceformat.h>
#include <QtCore/qelapsedtimer.h>

//  QSGThreadedRenderLoop::Window::Window()
extern "C" Q_DECL_EXPORT
QSGThreadedRenderLoop::Window *ritual_ZN21QSGThreadedRenderLoop6WindowC1Ev() {
  return new QSGThreadedRenderLoop::Window();
}

//  reads the data member QQuickWindow *
//      QSGThreadedRenderLoop::Window::window
extern "C" Q_DECL_EXPORT
QQuickWindow *ritual_get_21QSGThreadedRenderLoop6Window6window(
    QSGThreadedRenderLoop::Window *self) {
  return self->window;
}

//  writes the data member QQuickWindow *
//      QSGThreadedRenderLoop::Window::window
extern "C" Q_DECL_EXPORT
void ritual_set_21QSGThreadedRenderLoop6Window6window(
    QSGThreadedRenderLoop::Window *self,
    QQuickWindow *value) {
  self->window = value;
}

//  reads the data member QSGRenderThread *
//      QSGThreadedRenderLoop::Window::thread
extern "C" Q_DECL_EXPORT
QSGRenderThread *ritual_get_21QSGThreadedRenderLoop6Window6thread(
    QSGThreadedRenderLoop::Window *self) {
  return self->thread;
}

//  writes the data member QSGRenderThread *
//      QSGThreadedRenderLoop::Window::thread
extern "C" Q_DECL_EXPORT
void ritual_set_21QSGThreadedRenderLoop6Window6thread(
    QSGThreadedRenderLoop::Window *self,
    QSGRenderThread *value) {
  self->thread = value;
}

//  reads the data member QSurfaceFormat
//      QSGThreadedRenderLoop::Window::actualWindowFormat
extern "C" Q_DECL_EXPORT
QSurfaceFormat *ritual_get_21QSGThreadedRenderLoop6Window18actualWindowFormat(
    QSGThreadedRenderLoop::Window *self) {
  return &self->actualWindowFormat;
}

//  writes the data member QSurfaceFormat
//      QSGThreadedRenderLoop::Window::actualWindowFormat
extern "C" Q_DECL_EXPORT
void ritual_set_21QSGThreadedRenderLoop6Window18actualWindowFormat(
    QSGThreadedRenderLoop::Window *self,
    const QSurfaceFormat *value) {
  self->actualWindowFormat = *value;
}

//  reads the data member QElapsedTimer
//      QSGThreadedRenderLoop::Window::timeBetweenPolishAndSyncs
extern "C" Q_DECL_EXPORT
QElapsedTimer *ritual_get_21QSGThreadedRenderLoop6Window25timeBetweenPolishAndSyncs(
    QSGThreadedRenderLoop::Window *self) {
  return &self->timeBetweenPolishAndSyncs;
}

//  writes the data member QElapsedTimer
//      QSGThreadedRenderLoop::Window::timeBetweenPolishAndSyncs
extern "C" Q_DECL_EXPORT
void ritual_set_21QSGThreadedRenderLoop6Window25timeBetweenPolishAndSyncs(
    QSGThreadedRenderLoop::Window *self,
    const QElapsedTimer *value) {
  self->timeBetweenPolishAndSyncs = *value;
}

//  reads the data member float
//      QSGThreadedRenderLoop::Window::psTimeAccumulator
extern "C" Q_DECL_EXPORT
float ritual_get_21QSGThreadedRenderLoop6Window17psTimeAccumulator(
    QSGThreadedRenderLoop::Window *self) {
  return self->psTimeAccumulator;
}

//  writes the data member float
//      QSGThreadedRenderLoop::Window::psTimeAccumulator
extern "C" Q_DECL_EXPORT
void ritual_set_21QSGThreadedRenderLoop6Window17psTimeAccumulator(
    QSGThreadedRenderLoop::Window *self,
    float value) {
  self->psTimeAccumulator = value;
}

//  reads the data member int
//      QSGThreadedRenderLoop::Window::psTimeSampleCount
extern "C" Q_DECL_EXPORT
int ritual_get_21QSGThreadedRenderLoop6Window17psTimeSampleCount(
    QSGThreadedRenderLoop::Window *self) {
  return self->psTimeSampleCount;
}

//  writes the data member int
//      QSGThreadedRenderLoop::Window::psTimeSampleCount
extern "C" Q_DECL_EXPORT
void ritual_set_21QSGThreadedRenderLoop6Window17psTimeSampleCount(
    QSGThreadedRenderLoop::Window *self,
    int value) {
  self->psTimeSampleCount = value;
}

//  reads the data member uint
//      QSGThreadedRenderLoop::Window::updateDuringSync
extern "C" Q_DECL_EXPORT
uint ritual_get_21QSGThreadedRenderLoop6Window16updateDuringSync(
    QSGThreadedRenderLoop::Window *self) {
  return self->updateDuringSync;
}

//  writes the data member uint
//      QSGThreadedRenderLoop::Window::updateDuringSync
extern "C" Q_DECL_EXPORT
void ritual_set_21QSGThreadedRenderLoop6Window16updateDuringSync(
    QSGThreadedRenderLoop::Window *self,
    uint value) {
  self->updateDuringSync = value;
}

//  reads the data member uint QSGThreadedRenderLoop::Window::forceRenderPass
extern "C" Q_DECL_EXPORT
uint ritual_get_21QSGThreadedRenderLoop6Window15forceRenderPass(
    QSGThreadedRenderLoop::Window *self) {
  return self->forceRenderPass;
}

//  writes the data member uint
//      QSGThreadedRenderLoop::Window::forceRenderPass
extern "C" Q_DECL_EXPORT
void ritual_set_21QSGThreadedRenderLoop6Window15forceRenderPass(
    QSGThreadedRenderLoop::Window *self,
    uint value) {
  self->forceRenderPass = value;
}

//  reads the data member uint QSGThreadedRenderLoop::Window::badVSync
extern "C" Q_DECL_EXPORT
uint ritual_get_21QSGThreadedRenderLoop6Window8badVSync(
    QSGThreadedRenderLoop::Window *self) {
  return self->badVSync;
}

//  writes the data member uint QSGThreadedRenderLoop::Window::badVSync
extern "C" Q_DECL_EXPORT
void ritual_set_21QSGThreadedRenderLoop6Window8badVSync(
    QSGThreadedRenderLoop::Window *self,
    uint value) {
  self->badVSync = value;
}

#endif  // QT_CONFIG(thread)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#if QT_CONFIG(thread)

//  QList<QSGThreadedRenderLoop::Window>::QList()
extern "C" Q_DECL_EXPORT
QList<QSGThreadedRenderLoop::Window> *ritual_list_make_QSGThreadedRenderLoop__Window() {
  return new QList<QSGThreadedRenderLoop::Window>();
}

//  void QList<QSGThreadedRenderLoop::Window>::append(const
//      QSGThreadedRenderLoop::Window &value)
extern "C" Q_DECL_EXPORT
void ritual_list_add_QSGThreadedRenderLoop__Window(
    QList<QSGThreadedRenderLoop::Window> *self,
    const QSGThreadedRenderLoop::Window *element) {
  self->append(*element);
}

//  qsizetype QList<QSGThreadedRenderLoop::Window>::size() const
extern "C" Q_DECL_EXPORT
long long ritual_list_size_QSGThreadedRenderLoop__Window(
    const QList<QSGThreadedRenderLoop::Window> *self) {
  return self->size();
}

//  const QSGThreadedRenderLoop::Window
//      &QList<QSGThreadedRenderLoop::Window>::at(qsizetype i) const
extern "C" Q_DECL_EXPORT
QSGThreadedRenderLoop::Window *ritual_list_at_QSGThreadedRenderLoop__Window(
    const QList<QSGThreadedRenderLoop::Window> *self,
    long long index) {
  return new QSGThreadedRenderLoop::Window(self->at(index));
}

//  QList<QSGThreadedRenderLoop::Window>::~QList()
extern "C" Q_DECL_EXPORT
void ritual_list_drop_QSGThreadedRenderLoop__Window(
    QList<QSGThreadedRenderLoop::Window> *self) {
  delete self;
}

#endif  // QT_CONFIG(thread)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#if QT_CONFIG(thread)

//  QSGThreadedRenderLoop::Window::~Window()
extern "C" Q_DECL_EXPORT
void ritual_ZN21QSGThreadedRenderLoop6WindowD1Ev(
    QSGThreadedRenderLoop::Window *self) {
  delete self;
}

#endif  // QT_CONFIG(thread)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

#if QT_CONFIG(thread)

//  the QMetaType of QSGThreadedRenderLoop::Window, as QMetaType::fromType
//      gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QSGThreadedRenderLoop_Window() {
  return new QMetaType(QMetaType::fromType<QSGThreadedRenderLoop::Window>());
}

//  the QMetaType of QList<QSGThreadedRenderLoop::Window>, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_list_meta_type_QSGThreadedRenderLoop__Window() {
  return new QMetaType(QMetaType::fromType<QList<QSGThreadedRenderLoop::Window>>());
}

//  the QMetaSequence of QList<QSGThreadedRenderLoop::Window>, as
//      QMetaSequence::fromContainer gives it
extern "C" Q_DECL_EXPORT
QMetaSequence *ritual_list_meta_sequence_QSGThreadedRenderLoop__Window() {
  return new QMetaSequence(QMetaSequence::fromContainer<QList<QSGThreadedRenderLoop::Window>>());
}

#endif  // QT_CONFIG(thread)
