//  Written by dev_tooling.RitualGenerator from the records of
//  QtQuick/6.12.0/QtQuick/private/qsgsoftwarerenderloop_p.h, Qt 6.12.0.
//  Changes made here are lost.
#include <QtQuick/private/qtquickglobal_p.h>
#include <QtQuick/QtQuick>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQuick/private/qsgsoftwarerenderloop_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QSGSoftwareRenderLoop::WindowData::~WindowData()
extern "C" Q_DECL_EXPORT
void ritual_ZN21QSGSoftwareRenderLoop10WindowDataD1Ev(
    QSGSoftwareRenderLoop::WindowData *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QSGSoftwareRenderLoop::WindowData::WindowData()
extern "C" Q_DECL_EXPORT
QSGSoftwareRenderLoop::WindowData *ritual_ZN21QSGSoftwareRenderLoop10WindowDataC1Ev() {
  return new QSGSoftwareRenderLoop::WindowData();
}

//  QSGSoftwareRenderLoop::WindowData::WindowData(const
//      QSGSoftwareRenderLoop::WindowData &other)
extern "C" Q_DECL_EXPORT
QSGSoftwareRenderLoop::WindowData *ritual_ZN21QSGSoftwareRenderLoop10WindowDataC1ERKS0_(
    const QSGSoftwareRenderLoop::WindowData *other) {
  return new QSGSoftwareRenderLoop::WindowData(*other);
}

//  reads the data member bool
//      QSGSoftwareRenderLoop::WindowData::updatePending
extern "C" Q_DECL_EXPORT
bool ritual_get_21QSGSoftwareRenderLoop10WindowData13updatePending(
    QSGSoftwareRenderLoop::WindowData *self) {
  return self->updatePending;
}

//  writes the data member bool
//      QSGSoftwareRenderLoop::WindowData::updatePending
extern "C" Q_DECL_EXPORT
void ritual_set_21QSGSoftwareRenderLoop10WindowData13updatePending(
    QSGSoftwareRenderLoop::WindowData *self,
    bool value) {
  self->updatePending = value;
}

//  reads the data member bool QSGSoftwareRenderLoop::WindowData::grabOnly
extern "C" Q_DECL_EXPORT
bool ritual_get_21QSGSoftwareRenderLoop10WindowData8grabOnly(
    QSGSoftwareRenderLoop::WindowData *self) {
  return self->grabOnly;
}

//  writes the data member bool QSGSoftwareRenderLoop::WindowData::grabOnly
extern "C" Q_DECL_EXPORT
void ritual_set_21QSGSoftwareRenderLoop10WindowData8grabOnly(
    QSGSoftwareRenderLoop::WindowData *self,
    bool value) {
  self->grabOnly = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QSGSoftwareRenderLoop::WindowData, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QSGSoftwareRenderLoop_WindowData() {
  return new QMetaType(QMetaType::fromType<QSGSoftwareRenderLoop::WindowData>());
}
