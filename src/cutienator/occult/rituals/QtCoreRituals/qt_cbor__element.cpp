//  Written by dev_tooling.RitualGenerator from the records of
//  QtCore/6.12.0/QtCore/private/qcborvalue_p.h, Qt 6.12.0. Changes made here
//  are lost.
#include <QtCore/private/qglobal_p.h>
#include <QtCore/QtCore>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/private/qcborvalue_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QtCbor::Element::Element(qint64 v, QCborValue::Type t, ValueFlags f)
extern "C" Q_DECL_EXPORT
QtCbor::Element *ritual_ZN6QtCbor7ElementC1ExN10QCborValue4TypeE6QFlagsINS0_9ValueFlagEE(
    qint64 v,
    QCborValue::Type t,
    int f) {
  return new QtCbor::Element(
      v,
      t,
      QFlags<QtCbor::Element::ValueFlag>::fromInt(f));
}

//  QtCbor::Element::Element(QCborContainerPrivate *d, QCborValue::Type t,
//      ValueFlags f)
extern "C" Q_DECL_EXPORT
QtCbor::Element *ritual_ZN6QtCbor7ElementC1EP21QCborContainerPrivateN10QCborValue4TypeE6QFlagsINS0_9ValueFlagEE(
    QCborContainerPrivate *d,
    QCborValue::Type t,
    int f) {
  return new QtCbor::Element(
      d,
      t,
      QFlags<QtCbor::Element::ValueFlag>::fromInt(f));
}

//  double QtCbor::Element::fpvalue() const
extern "C" Q_DECL_EXPORT
double ritual_ZNK6QtCbor7Element7fpvalueEv(const QtCbor::Element *self) {
  return self->fpvalue();
}

//  QtCbor::Element::~Element()
extern "C" Q_DECL_EXPORT
void ritual_ZN6QtCbor7ElementD1Ev(QtCbor::Element *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtCore/qlist.h>

//  QtCbor::Element::Element(const QtCbor::Element &other)
extern "C" Q_DECL_EXPORT
QtCbor::Element *ritual_ZN6QtCbor7ElementC1ERKS0_(
    const QtCbor::Element *other) {
  return new QtCbor::Element(*other);
}

//  reads the data member QCborValue::Type QtCbor::Element::type
extern "C" Q_DECL_EXPORT
QCborValue::Type ritual_get_6QtCbor7Element4type(QtCbor::Element *self) {
  return self->type;
}

//  writes the data member QCborValue::Type QtCbor::Element::type
extern "C" Q_DECL_EXPORT
void ritual_set_6QtCbor7Element4type(
    QtCbor::Element *self,
    QCborValue::Type value) {
  self->type = value;
}

//  reads the data member ValueFlags QtCbor::Element::flags
extern "C" Q_DECL_EXPORT
int ritual_get_6QtCbor7Element5flags(QtCbor::Element *self) {
  return static_cast<int>(self->flags.toInt());
}

//  writes the data member ValueFlags QtCbor::Element::flags
extern "C" Q_DECL_EXPORT
void ritual_set_6QtCbor7Element5flags(QtCbor::Element *self, int value) {
  self->flags = QFlags<QtCbor::Element::ValueFlag>::fromInt(value);
}

//  QList<QtCbor::Element>::QList()
extern "C" Q_DECL_EXPORT
QList<QtCbor::Element> *ritual_list_make_QtCbor__Element() {
  return new QList<QtCbor::Element>();
}

//  void QList<QtCbor::Element>::append(const QtCbor::Element &value)
extern "C" Q_DECL_EXPORT
void ritual_list_add_QtCbor__Element(
    QList<QtCbor::Element> *self,
    const QtCbor::Element *element) {
  self->append(*element);
}

//  qsizetype QList<QtCbor::Element>::size() const
extern "C" Q_DECL_EXPORT
long long ritual_list_size_QtCbor__Element(
    const QList<QtCbor::Element> *self) {
  return self->size();
}

//  const QtCbor::Element &QList<QtCbor::Element>::at(qsizetype i) const
extern "C" Q_DECL_EXPORT
QtCbor::Element *ritual_list_at_QtCbor__Element(
    const QList<QtCbor::Element> *self,
    long long index) {
  return new QtCbor::Element(self->at(index));
}

//  QList<QtCbor::Element>::~QList()
extern "C" Q_DECL_EXPORT
void ritual_list_drop_QtCbor__Element(QList<QtCbor::Element> *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QtCbor::Element, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QtCbor_Element() {
  return new QMetaType(QMetaType::fromType<QtCbor::Element>());
}

//  the QMetaType of QList<QtCbor::Element>, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_list_meta_type_QtCbor__Element() {
  return new QMetaType(QMetaType::fromType<QList<QtCbor::Element>>());
}

//  the QMetaSequence of QList<QtCbor::Element>, as
//      QMetaSequence::fromContainer gives it
extern "C" Q_DECL_EXPORT
QMetaSequence *ritual_list_meta_sequence_QtCbor__Element() {
  return new QMetaSequence(QMetaSequence::fromContainer<QList<QtCbor::Element>>());
}
