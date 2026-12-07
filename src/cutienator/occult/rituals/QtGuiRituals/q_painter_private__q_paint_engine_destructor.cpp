//  Written by dev_tooling.RitualGenerator from the records of
//  QtGui/6.12.0/QtGui/private/qpainter_p.h, Qt 6.12.0. Changes made here are
//  lost.
#include <QtGui/private/qtguiglobal_p.h>
#include <QtGui/QtGui>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtGui/private/qpainter_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  void QPainterPrivate::QPaintEngineDestructor::operator()(QPaintEngine
//      *pe) const
extern "C" Q_DECL_EXPORT
void ritual_ZNK15QPainterPrivate22QPaintEngineDestructorclEP12QPaintEngine(
    const QPainterPrivate::QPaintEngineDestructor *self,
    QPaintEngine *pe) {
  self->operator()(pe);
}

//  QPainterPrivate::QPaintEngineDestructor::~QPaintEngineDestructor()
extern "C" Q_DECL_EXPORT
void ritual_ZN15QPainterPrivate22QPaintEngineDestructorD1Ev(
    QPainterPrivate::QPaintEngineDestructor *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QPainterPrivate::QPaintEngineDestructor::QPaintEngineDestructor()
extern "C" Q_DECL_EXPORT
QPainterPrivate::QPaintEngineDestructor *ritual_ZN15QPainterPrivate22QPaintEngineDestructorC1Ev() {
  return new QPainterPrivate::QPaintEngineDestructor();
}

//  QPainterPrivate::QPaintEngineDestructor::QPaintEngineDestructor(const
//      QPainterPrivate::QPaintEngineDestructor &other)
extern "C" Q_DECL_EXPORT
QPainterPrivate::QPaintEngineDestructor *ritual_ZN15QPainterPrivate22QPaintEngineDestructorC1ERKS0_(
    const QPainterPrivate::QPaintEngineDestructor *other) {
  return new QPainterPrivate::QPaintEngineDestructor(*other);
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QPainterPrivate::QPaintEngineDestructor, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QPainterPrivate_QPaintEngineDestructor() {
  return new QMetaType(QMetaType::fromType<QPainterPrivate::QPaintEngineDestructor>());
}
