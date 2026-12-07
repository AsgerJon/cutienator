//  Written by dev_tooling.RitualGenerator from the records of
//  QtQml/qjslist.h, Qt 6.12.0. Edited by hand on 2026-11-25: added by hand,
//  instances of templates of the class: 2. Kept as it is when the generator
//  runs again.
#include <QtQml/QtQml>
#include <QtQml/qjslist.h>

//  void QJSListForOfIterator::init()
extern "C" Q_DECL_EXPORT
void ritual_ZN20QJSListForOfIterator4initEv(QJSListForOfIterator *self) {
  self->init();
}

//  QJSListForOfIterator::~QJSListForOfIterator()
extern "C" Q_DECL_EXPORT
void ritual_ZN20QJSListForOfIteratorD1Ev(QJSListForOfIterator *self) {
  delete self;
}

typedef QJSList<QQmlListProperty<QObject>, QObject *> CuteQJSListOfObject;

//  bool QJSListForOfIterator::hasNext<QQmlListProperty<QObject>, QObject
//      *>(const QJSList<QQmlListProperty<QObject>, QObject *> &list) const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK20QJSListForOfIterator7hasNextI16QQmlListPropertyI7QObjectEPS2_EEbRK7QJSListIT_T0_E(
    const QJSListForOfIterator *self,
    const CuteQJSListOfObject *list) {
  return self->hasNext<QQmlListProperty<QObject>, QObject *>(*list);
}

//  QObject *QJSListForOfIterator::next<QQmlListProperty<QObject>, QObject
//      *>(const QJSList<QQmlListProperty<QObject>, QObject *> &list)
extern "C" Q_DECL_EXPORT
QObject * ritual_ZN20QJSListForOfIterator4nextI16QQmlListPropertyI7QObjectEPS2_EET0_RK7QJSListIT_S5_E(
    QJSListForOfIterator *self,
    const CuteQJSListOfObject *list) {
  return self->next<QQmlListProperty<QObject>, QObject *>(*list);
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QJSListForOfIterator::QJSListForOfIterator()
extern "C" Q_DECL_EXPORT
QJSListForOfIterator *ritual_ZN20QJSListForOfIteratorC1Ev() {
  return new QJSListForOfIterator();
}

//  QJSListForOfIterator::QJSListForOfIterator(const QJSListForOfIterator
//      &other)
extern "C" Q_DECL_EXPORT
QJSListForOfIterator *ritual_ZN20QJSListForOfIteratorC1ERKS_(
    const QJSListForOfIterator *other) {
  return new QJSListForOfIterator(*other);
}

//  reads the data member qsizetype QJSListForOfIterator::m_index
extern "C" Q_DECL_EXPORT
qsizetype ritual_get_20QJSListForOfIterator7m_index(
    QJSListForOfIterator *self) {
  return self->m_index;
}

//  writes the data member qsizetype QJSListForOfIterator::m_index
extern "C" Q_DECL_EXPORT
void ritual_set_20QJSListForOfIterator7m_index(
    QJSListForOfIterator *self,
    qsizetype value) {
  self->m_index = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QJSListForOfIterator, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QJSListForOfIterator() {
  return new QMetaType(QMetaType::fromType<QJSListForOfIterator>());
}
