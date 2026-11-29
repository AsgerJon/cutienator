//  Written by dev_tooling.RitualGenerator from the records of
//  QtGui/qevent.h, Qt 6.12.0. Changes made here are lost.
#include <QtGui/qtguiglobal.h>
#if !defined(QT_NO_INPUTMETHOD)
#include <QtGui/qevent.h>
#include <QtCore/qvariant.h>

//  QInputMethodEvent::Attribute::Attribute(AttributeType typ, int s, int l,
//      QVariant val)
extern "C" Q_DECL_EXPORT
QInputMethodEvent::Attribute *ritual_ZN17QInputMethodEvent9AttributeC1ENS_13AttributeTypeEii8QVariant(
    QInputMethodEvent::AttributeType typ,
    int s,
    int l,
    const QVariant *val) {
  return new QInputMethodEvent::Attribute(typ, s, l, *val);
}

//  QInputMethodEvent::Attribute::Attribute(AttributeType typ, int s, int l)
extern "C" Q_DECL_EXPORT
QInputMethodEvent::Attribute *ritual_ZN17QInputMethodEvent9AttributeC1ENS_13AttributeTypeEii(
    QInputMethodEvent::AttributeType typ,
    int s,
    int l) {
  return new QInputMethodEvent::Attribute(typ, s, l);
}

//  QInputMethodEvent::Attribute::~Attribute()
extern "C" Q_DECL_EXPORT
void ritual_ZN17QInputMethodEvent9AttributeD1Ev(
    QInputMethodEvent::Attribute *self) {
  delete self;
}

#endif  // !defined(QT_NO_INPUTMETHOD)

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#if !defined(QT_NO_INPUTMETHOD)
#include <QtCore/qlist.h>

//  QInputMethodEvent::Attribute::Attribute(const
//      QInputMethodEvent::Attribute &other)
extern "C" Q_DECL_EXPORT
QInputMethodEvent::Attribute *ritual_ZN17QInputMethodEvent9AttributeC1ERKS0_(
    const QInputMethodEvent::Attribute *other) {
  return new QInputMethodEvent::Attribute(*other);
}

//  reads the data member AttributeType QInputMethodEvent::Attribute::type
extern "C" Q_DECL_EXPORT
QInputMethodEvent::AttributeType ritual_get_17QInputMethodEvent9Attribute4type(
    QInputMethodEvent::Attribute *self) {
  return self->type;
}

//  writes the data member AttributeType QInputMethodEvent::Attribute::type
extern "C" Q_DECL_EXPORT
void ritual_set_17QInputMethodEvent9Attribute4type(
    QInputMethodEvent::Attribute *self,
    QInputMethodEvent::AttributeType value) {
  self->type = value;
}

//  reads the data member int QInputMethodEvent::Attribute::start
extern "C" Q_DECL_EXPORT
int ritual_get_17QInputMethodEvent9Attribute5start(
    QInputMethodEvent::Attribute *self) {
  return self->start;
}

//  writes the data member int QInputMethodEvent::Attribute::start
extern "C" Q_DECL_EXPORT
void ritual_set_17QInputMethodEvent9Attribute5start(
    QInputMethodEvent::Attribute *self,
    int value) {
  self->start = value;
}

//  reads the data member int QInputMethodEvent::Attribute::length
extern "C" Q_DECL_EXPORT
int ritual_get_17QInputMethodEvent9Attribute6length(
    QInputMethodEvent::Attribute *self) {
  return self->length;
}

//  writes the data member int QInputMethodEvent::Attribute::length
extern "C" Q_DECL_EXPORT
void ritual_set_17QInputMethodEvent9Attribute6length(
    QInputMethodEvent::Attribute *self,
    int value) {
  self->length = value;
}

//  reads the data member QVariant QInputMethodEvent::Attribute::value
extern "C" Q_DECL_EXPORT
QVariant *ritual_get_17QInputMethodEvent9Attribute5value(
    QInputMethodEvent::Attribute *self) {
  return &self->value;
}

//  writes the data member QVariant QInputMethodEvent::Attribute::value
extern "C" Q_DECL_EXPORT
void ritual_set_17QInputMethodEvent9Attribute5value(
    QInputMethodEvent::Attribute *self,
    const QVariant *value) {
  self->value = *value;
}

//  QList<QInputMethodEvent::Attribute>::QList()
extern "C" Q_DECL_EXPORT
QList<QInputMethodEvent::Attribute> *ritual_list_make_QInputMethodEvent__Attribute() {
  return new QList<QInputMethodEvent::Attribute>();
}

//  void QList<QInputMethodEvent::Attribute>::append(const
//      QInputMethodEvent::Attribute &value)
extern "C" Q_DECL_EXPORT
void ritual_list_add_QInputMethodEvent__Attribute(
    QList<QInputMethodEvent::Attribute> *self,
    const QInputMethodEvent::Attribute *element) {
  self->append(*element);
}

//  qsizetype QList<QInputMethodEvent::Attribute>::size() const
extern "C" Q_DECL_EXPORT
long long ritual_list_size_QInputMethodEvent__Attribute(
    const QList<QInputMethodEvent::Attribute> *self) {
  return self->size();
}

//  const QInputMethodEvent::Attribute
//      &QList<QInputMethodEvent::Attribute>::at(qsizetype i) const
extern "C" Q_DECL_EXPORT
QInputMethodEvent::Attribute *ritual_list_at_QInputMethodEvent__Attribute(
    const QList<QInputMethodEvent::Attribute> *self,
    long long index) {
  return new QInputMethodEvent::Attribute(self->at(index));
}

//  QList<QInputMethodEvent::Attribute>::~QList()
extern "C" Q_DECL_EXPORT
void ritual_list_drop_QInputMethodEvent__Attribute(
    QList<QInputMethodEvent::Attribute> *self) {
  delete self;
}

#endif  // !defined(QT_NO_INPUTMETHOD)
