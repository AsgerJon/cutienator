//  Written by dev_tooling.RitualGenerator from the records of
//  QtGui/6.12.0/QtGui/private/qrhi_p.h, Qt 6.12.0. Changes made here are
//  lost.
#include <QtGui/6.12.0/QtGui/private/qtguiglobal_p.h>
#include <QtGui/QtGui>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtGui/6.12.0/QtGui/private/qrhi_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QRhiPassResourceTracker::Buffer::~Buffer()
extern "C" Q_DECL_EXPORT
void ritual_ZN23QRhiPassResourceTracker6BufferD1Ev(
    QRhiPassResourceTracker::Buffer *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QRhiPassResourceTracker::Buffer::Buffer()
extern "C" Q_DECL_EXPORT
QRhiPassResourceTracker::Buffer *ritual_ZN23QRhiPassResourceTracker6BufferC1Ev() {
  return new QRhiPassResourceTracker::Buffer();
}

//  QRhiPassResourceTracker::Buffer::Buffer(const
//      QRhiPassResourceTracker::Buffer &other)
extern "C" Q_DECL_EXPORT
QRhiPassResourceTracker::Buffer *ritual_ZN23QRhiPassResourceTracker6BufferC1ERKS0_(
    const QRhiPassResourceTracker::Buffer *other) {
  return new QRhiPassResourceTracker::Buffer(*other);
}

//  reads the data member int QRhiPassResourceTracker::Buffer::slot
extern "C" Q_DECL_EXPORT
int ritual_get_23QRhiPassResourceTracker6Buffer4slot(
    QRhiPassResourceTracker::Buffer *self) {
  return self->slot;
}

//  writes the data member int QRhiPassResourceTracker::Buffer::slot
extern "C" Q_DECL_EXPORT
void ritual_set_23QRhiPassResourceTracker6Buffer4slot(
    QRhiPassResourceTracker::Buffer *self,
    int value) {
  self->slot = value;
}

//  reads the data member BufferAccess
//      QRhiPassResourceTracker::Buffer::access
extern "C" Q_DECL_EXPORT
QRhiPassResourceTracker::BufferAccess ritual_get_23QRhiPassResourceTracker6Buffer6access(
    QRhiPassResourceTracker::Buffer *self) {
  return self->access;
}

//  writes the data member BufferAccess
//      QRhiPassResourceTracker::Buffer::access
extern "C" Q_DECL_EXPORT
void ritual_set_23QRhiPassResourceTracker6Buffer6access(
    QRhiPassResourceTracker::Buffer *self,
    QRhiPassResourceTracker::BufferAccess value) {
  self->access = value;
}

//  reads the data member BufferStage QRhiPassResourceTracker::Buffer::stage
extern "C" Q_DECL_EXPORT
QRhiPassResourceTracker::BufferStage ritual_get_23QRhiPassResourceTracker6Buffer5stage(
    QRhiPassResourceTracker::Buffer *self) {
  return self->stage;
}

//  writes the data member BufferStage QRhiPassResourceTracker::Buffer::stage
extern "C" Q_DECL_EXPORT
void ritual_set_23QRhiPassResourceTracker6Buffer5stage(
    QRhiPassResourceTracker::Buffer *self,
    QRhiPassResourceTracker::BufferStage value) {
  self->stage = value;
}

//  reads the data member UsageState
//      QRhiPassResourceTracker::Buffer::stateAtPassBegin
extern "C" Q_DECL_EXPORT
QRhiPassResourceTracker::UsageState *ritual_get_23QRhiPassResourceTracker6Buffer16stateAtPassBegin(
    QRhiPassResourceTracker::Buffer *self) {
  return &self->stateAtPassBegin;
}

//  writes the data member UsageState
//      QRhiPassResourceTracker::Buffer::stateAtPassBegin
extern "C" Q_DECL_EXPORT
void ritual_set_23QRhiPassResourceTracker6Buffer16stateAtPassBegin(
    QRhiPassResourceTracker::Buffer *self,
    const QRhiPassResourceTracker::UsageState *value) {
  self->stateAtPassBegin = *value;
}
