//  Written by dev_tooling.RitualGenerator from the records of
//  QtQuick/6.12.0/QtQuick/private/qsgsoftwarethreadedrenderloop_p.h, Qt
//  6.12.0. Changes made here are lost.
#include <QtCore/qglobal.h>
#include <QtQuick/qtquickglobal.h>
#include <QtQuick/private/qtquickglobal_p.h>
#if QT_CONFIG(thread)
#include <QtQuick/private/qtquickglobal_p.h>
#include <QtQuick/QtQuick>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQuick/private/qsgsoftwarethreadedrenderloop_p.h>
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

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#if QT_CONFIG(thread)

//  QList<QSGSoftwareThreadedRenderLoop::WindowData>::QList()
extern "C" Q_DECL_EXPORT
QList<QSGSoftwareThreadedRenderLoop::WindowData> *ritual_list_make_QSGSoftwareThreadedRenderLoop__WindowData() {
  return new QList<QSGSoftwareThreadedRenderLoop::WindowData>();
}

//  void QList<QSGSoftwareThreadedRenderLoop::WindowData>::append(const
//      QSGSoftwareThreadedRenderLoop::WindowData &value)
extern "C" Q_DECL_EXPORT
void ritual_list_add_QSGSoftwareThreadedRenderLoop__WindowData(
    QList<QSGSoftwareThreadedRenderLoop::WindowData> *self,
    const QSGSoftwareThreadedRenderLoop::WindowData *element) {
  self->append(*element);
}

//  qsizetype QList<QSGSoftwareThreadedRenderLoop::WindowData>::size() const
extern "C" Q_DECL_EXPORT
long long ritual_list_size_QSGSoftwareThreadedRenderLoop__WindowData(
    const QList<QSGSoftwareThreadedRenderLoop::WindowData> *self) {
  return self->size();
}

//  const QSGSoftwareThreadedRenderLoop::WindowData
//      &QList<QSGSoftwareThreadedRenderLoop::WindowData>::at(qsizetype i)
//      const
extern "C" Q_DECL_EXPORT
QSGSoftwareThreadedRenderLoop::WindowData *ritual_list_at_QSGSoftwareThreadedRenderLoop__WindowData(
    const QList<QSGSoftwareThreadedRenderLoop::WindowData> *self,
    long long index) {
  return new QSGSoftwareThreadedRenderLoop::WindowData(self->at(index));
}

//  QList<QSGSoftwareThreadedRenderLoop::WindowData>::~QList()
extern "C" Q_DECL_EXPORT
void ritual_list_drop_QSGSoftwareThreadedRenderLoop__WindowData(
    QList<QSGSoftwareThreadedRenderLoop::WindowData> *self) {
  delete self;
}

#endif  // QT_CONFIG(thread)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#if QT_CONFIG(thread)

//  QSGSoftwareThreadedRenderLoop::WindowData::~WindowData()
extern "C" Q_DECL_EXPORT
void ritual_ZN29QSGSoftwareThreadedRenderLoop10WindowDataD1Ev(
    QSGSoftwareThreadedRenderLoop::WindowData *self) {
  delete self;
}

#endif  // QT_CONFIG(thread)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

#if QT_CONFIG(thread)

//  the QMetaType of QSGSoftwareThreadedRenderLoop::WindowData, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QSGSoftwareThreadedRenderLoop_WindowData() {
  return new QMetaType(QMetaType::fromType<QSGSoftwareThreadedRenderLoop::WindowData>());
}

//  the QMetaType of QList<QSGSoftwareThreadedRenderLoop::WindowData>, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_list_meta_type_QSGSoftwareThreadedRenderLoop__WindowData() {
  return new QMetaType(QMetaType::fromType<QList<QSGSoftwareThreadedRenderLoop::WindowData>>());
}

//  the QMetaSequence of QList<QSGSoftwareThreadedRenderLoop::WindowData>, as
//      QMetaSequence::fromContainer gives it
extern "C" Q_DECL_EXPORT
QMetaSequence *ritual_list_meta_sequence_QSGSoftwareThreadedRenderLoop__WindowData() {
  return new QMetaSequence(QMetaSequence::fromContainer<QList<QSGSoftwareThreadedRenderLoop::WindowData>>());
}

#endif  // QT_CONFIG(thread)
