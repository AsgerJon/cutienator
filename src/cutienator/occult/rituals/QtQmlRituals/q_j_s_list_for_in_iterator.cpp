//  Written by dev_tooling.RitualGenerator from the records of
//  QtQml/qjslist.h, Qt 6.12.0. Edited by hand on 2026-11-25: added by hand,
//  instances of templates of the class: 1. Kept as it is when the generator
//  runs again.
#include <QtQml/QtQml>
#include <QtQml/qjslist.h>

//  bool QJSListForInIterator::hasNext() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK20QJSListForInIterator7hasNextEv(
    const QJSListForInIterator *self) {
  return self->hasNext();
}

//  qsizetype QJSListForInIterator::next()
extern "C" Q_DECL_EXPORT
qsizetype ritual_ZN20QJSListForInIterator4nextEv(
    QJSListForInIterator *self) {
  return self->next();
}

//  QJSListForInIterator::~QJSListForInIterator()
extern "C" Q_DECL_EXPORT
void ritual_ZN20QJSListForInIteratorD1Ev(QJSListForInIterator *self) {
  delete self;
}

typedef QJSList<QQmlListProperty<QObject>, QObject *> CuteQJSListOfObject;

//  void QJSListForInIterator::init<QQmlListProperty<QObject>, QObject
//      *>(const QJSList<QQmlListProperty<QObject>, QObject *> &list)
extern "C" Q_DECL_EXPORT
void ritual_ZN20QJSListForInIterator4initI16QQmlListPropertyI7QObjectEPS2_EEvRK7QJSListIT_T0_E(
    QJSListForInIterator *self,
    const CuteQJSListOfObject *list) {
  self->init<QQmlListProperty<QObject>, QObject *>(*list);
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QJSListForInIterator::QJSListForInIterator()
extern "C" Q_DECL_EXPORT
QJSListForInIterator *ritual_ZN20QJSListForInIteratorC1Ev() {
  return new QJSListForInIterator();
}

//  QJSListForInIterator::QJSListForInIterator(const QJSListForInIterator
//      &other)
extern "C" Q_DECL_EXPORT
QJSListForInIterator *ritual_ZN20QJSListForInIteratorC1ERKS_(
    const QJSListForInIterator *other) {
  return new QJSListForInIterator(*other);
}

//  reads the data member qsizetype QJSListForInIterator::m_index
extern "C" Q_DECL_EXPORT
qsizetype ritual_get_20QJSListForInIterator7m_index(
    QJSListForInIterator *self) {
  return self->m_index;
}

//  writes the data member qsizetype QJSListForInIterator::m_index
extern "C" Q_DECL_EXPORT
void ritual_set_20QJSListForInIterator7m_index(
    QJSListForInIterator *self,
    qsizetype value) {
  self->m_index = value;
}

//  reads the data member qsizetype QJSListForInIterator::m_size
extern "C" Q_DECL_EXPORT
qsizetype ritual_get_20QJSListForInIterator6m_size(
    QJSListForInIterator *self) {
  return self->m_size;
}

//  writes the data member qsizetype QJSListForInIterator::m_size
extern "C" Q_DECL_EXPORT
void ritual_set_20QJSListForInIterator6m_size(
    QJSListForInIterator *self,
    qsizetype value) {
  self->m_size = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QJSListForInIterator, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QJSListForInIterator() {
  return new QMetaType(QMetaType::fromType<QJSListForInIterator>());
}
