//  Written by dev_tooling.RitualGenerator from the records of
//  QtGui/6.12.0/QtGui/private/qpathclipper_p.h, Qt 6.12.0. Changes made here
//  are lost.
#include <QtGui/private/qtguiglobal_p.h>
#include <QtGui/QtGui>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtGui/private/qpathclipper_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  bool QPathSegments::Intersection::operator<(const Intersection &o) const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK13QPathSegments12IntersectionltERKS0_(
    const QPathSegments::Intersection *self,
    const QPathSegments::Intersection *o) {
  return self->operator<(*o);
}

//  QPathSegments::Intersection::~Intersection()
extern "C" Q_DECL_EXPORT
void ritual_ZN13QPathSegments12IntersectionD1Ev(
    QPathSegments::Intersection *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QPathSegments::Intersection::Intersection()
extern "C" Q_DECL_EXPORT
QPathSegments::Intersection *ritual_ZN13QPathSegments12IntersectionC1Ev() {
  return new QPathSegments::Intersection();
}

//  QPathSegments::Intersection::Intersection(const
//      QPathSegments::Intersection &other)
extern "C" Q_DECL_EXPORT
QPathSegments::Intersection *ritual_ZN13QPathSegments12IntersectionC1ERKS0_(
    const QPathSegments::Intersection *other) {
  return new QPathSegments::Intersection(*other);
}

//  reads the data member qreal QPathSegments::Intersection::t
extern "C" Q_DECL_EXPORT
qreal ritual_get_13QPathSegments12Intersection1t(
    QPathSegments::Intersection *self) {
  return self->t;
}

//  writes the data member qreal QPathSegments::Intersection::t
extern "C" Q_DECL_EXPORT
void ritual_set_13QPathSegments12Intersection1t(
    QPathSegments::Intersection *self,
    qreal value) {
  self->t = value;
}

//  reads the data member int QPathSegments::Intersection::vertex
extern "C" Q_DECL_EXPORT
int ritual_get_13QPathSegments12Intersection6vertex(
    QPathSegments::Intersection *self) {
  return self->vertex;
}

//  writes the data member int QPathSegments::Intersection::vertex
extern "C" Q_DECL_EXPORT
void ritual_set_13QPathSegments12Intersection6vertex(
    QPathSegments::Intersection *self,
    int value) {
  self->vertex = value;
}

//  reads the data member int QPathSegments::Intersection::next
extern "C" Q_DECL_EXPORT
int ritual_get_13QPathSegments12Intersection4next(
    QPathSegments::Intersection *self) {
  return self->next;
}

//  writes the data member int QPathSegments::Intersection::next
extern "C" Q_DECL_EXPORT
void ritual_set_13QPathSegments12Intersection4next(
    QPathSegments::Intersection *self,
    int value) {
  self->next = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QPathSegments::Intersection, as QMetaType::fromType
//      gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QPathSegments_Intersection() {
  return new QMetaType(QMetaType::fromType<QPathSegments::Intersection>());
}
