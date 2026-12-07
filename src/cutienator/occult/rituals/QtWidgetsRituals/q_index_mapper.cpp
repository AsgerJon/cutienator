//  Written by dev_tooling.RitualGenerator from the records of
//  QtWidgets/6.12.0/QtWidgets/private/qcompleter_p.h, Qt 6.12.0. Changes
//  made here are lost.
#include <QtWidgets/qtwidgetsglobal.h>
#include <QtWidgets/private/qtwidgetsglobal_p.h>
#if QT_CONFIG(completer)
#if QT_CONFIG(completer)
#include <QtWidgets/private/qtwidgetsglobal_p.h>
#include <QtWidgets/QtWidgets>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtWidgets/private/qcompleter_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QIndexMapper::QIndexMapper()
extern "C" Q_DECL_EXPORT
QIndexMapper *ritual_ZN12QIndexMapperC1Ev() {
  return new QIndexMapper();
}

//  QIndexMapper::QIndexMapper(int f, int t)
extern "C" Q_DECL_EXPORT
QIndexMapper *ritual_ZN12QIndexMapperC1Eii(int f, int t) {
  return new QIndexMapper(f, t);
}

//  QIndexMapper::QIndexMapper(const QList<int> &vec)
extern "C" Q_DECL_EXPORT
QIndexMapper *ritual_ZN12QIndexMapperC1ERK5QListIiE(const QList<int> *vec) {
  return new QIndexMapper(*vec);
}

//  int QIndexMapper::count() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK12QIndexMapper5countEv(const QIndexMapper *self) {
  return self->count();
}

//  int QIndexMapper::operator[](int index) const
extern "C" Q_DECL_EXPORT
int ritual_ZNK12QIndexMapperixEi(const QIndexMapper *self, int index) {
  return self->operator[](index);
}

//  int QIndexMapper::indexOf(int x) const
extern "C" Q_DECL_EXPORT
int ritual_ZNK12QIndexMapper7indexOfEi(const QIndexMapper *self, int x) {
  return self->indexOf(x);
}

//  bool QIndexMapper::isValid() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK12QIndexMapper7isValidEv(const QIndexMapper *self) {
  return self->isValid();
}

//  bool QIndexMapper::isEmpty() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK12QIndexMapper7isEmptyEv(const QIndexMapper *self) {
  return self->isEmpty();
}

//  void QIndexMapper::append(int x)
extern "C" Q_DECL_EXPORT
void ritual_ZN12QIndexMapper6appendEi(QIndexMapper *self, int x) {
  self->append(x);
}

//  int QIndexMapper::first() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK12QIndexMapper5firstEv(const QIndexMapper *self) {
  return self->first();
}

//  int QIndexMapper::last() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK12QIndexMapper4lastEv(const QIndexMapper *self) {
  return self->last();
}

//  int QIndexMapper::from() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK12QIndexMapper4fromEv(const QIndexMapper *self) {
  return self->from();
}

//  int QIndexMapper::to() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK12QIndexMapper2toEv(const QIndexMapper *self) {
  return self->to();
}

//  int QIndexMapper::cost() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK12QIndexMapper4costEv(const QIndexMapper *self) {
  return self->cost();
}

//  QIndexMapper::~QIndexMapper()
extern "C" Q_DECL_EXPORT
void ritual_ZN12QIndexMapperD1Ev(QIndexMapper *self) {
  delete self;
}

#endif  // QT_CONFIG(completer)
#endif  // QT_CONFIG(completer)

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#if QT_CONFIG(completer)
#if QT_CONFIG(completer)
#include <QtCore/qlist.h>

//  QIndexMapper::QIndexMapper(const QIndexMapper &other)
extern "C" Q_DECL_EXPORT
QIndexMapper *ritual_ZN12QIndexMapperC1ERKS_(const QIndexMapper *other) {
  return new QIndexMapper(*other);
}

//  reads the data member bool QIndexMapper::v
extern "C" Q_DECL_EXPORT
bool ritual_get_12QIndexMapper1v(QIndexMapper *self) {
  return self->v;
}

//  writes the data member bool QIndexMapper::v
extern "C" Q_DECL_EXPORT
void ritual_set_12QIndexMapper1v(QIndexMapper *self, bool value) {
  self->v = value;
}

//  reads the data member QList<int> QIndexMapper::vector
extern "C" Q_DECL_EXPORT
QList<int> *ritual_get_12QIndexMapper6vector(QIndexMapper *self) {
  return &self->vector;
}

//  writes the data member QList<int> QIndexMapper::vector
extern "C" Q_DECL_EXPORT
void ritual_set_12QIndexMapper6vector(
    QIndexMapper *self,
    const QList<int> *value) {
  self->vector = *value;
}

//  reads the data member int QIndexMapper::f
extern "C" Q_DECL_EXPORT
int ritual_get_12QIndexMapper1f(QIndexMapper *self) {
  return self->f;
}

//  writes the data member int QIndexMapper::f
extern "C" Q_DECL_EXPORT
void ritual_set_12QIndexMapper1f(QIndexMapper *self, int value) {
  self->f = value;
}

//  reads the data member int QIndexMapper::t
extern "C" Q_DECL_EXPORT
int ritual_get_12QIndexMapper1t(QIndexMapper *self) {
  return self->t;
}

//  writes the data member int QIndexMapper::t
extern "C" Q_DECL_EXPORT
void ritual_set_12QIndexMapper1t(QIndexMapper *self, int value) {
  self->t = value;
}

#endif  // QT_CONFIG(completer)
#endif  // QT_CONFIG(completer)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

#if QT_CONFIG(completer)
#if QT_CONFIG(completer)

//  the QMetaType of QIndexMapper, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QIndexMapper() {
  return new QMetaType(QMetaType::fromType<QIndexMapper>());
}

#endif  // QT_CONFIG(completer)
#endif  // QT_CONFIG(completer)
