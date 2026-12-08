//  Written by dev_tooling.RitualGenerator from the records of
//  QtTaskTree/qtasktree.h, Qt 6.12.0. Changes made here are lost.
#include <QtTaskTree/qtasktree.h>

//  QtTaskTree::Iterator::LazyList::LazyList()
extern "C" Q_DECL_EXPORT
QtTaskTree::Iterator::LazyList *ritual_ZN10QtTaskTree8Iterator8LazyListC1Ev() {
  return new QtTaskTree::Iterator::LazyList();
}

//  reads the data member const void *(*)(const void *, qsizetype)
//      QtTaskTree::Iterator::LazyList::m_valueGetter
extern "C" Q_DECL_EXPORT
void *ritual_get_10QtTaskTree8Iterator8LazyList13m_valueGetter(
    QtTaskTree::Iterator::LazyList *self) {
  return reinterpret_cast<void *>(self->m_valueGetter);
}

//  reads the data member qsizetype (*)(const void *)
//      QtTaskTree::Iterator::LazyList::m_listSizer
extern "C" Q_DECL_EXPORT
void *ritual_get_10QtTaskTree8Iterator8LazyList11m_listSizer(
    QtTaskTree::Iterator::LazyList *self) {
  return reinterpret_cast<void *>(self->m_listSizer);
}

//  writes the data member qsizetype (*)(const void *)
//      QtTaskTree::Iterator::LazyList::m_listSizer
extern "C" Q_DECL_EXPORT
void ritual_set_10QtTaskTree8Iterator8LazyList11m_listSizer(
    QtTaskTree::Iterator::LazyList *self,
    void *value) {
  self->m_listSizer = reinterpret_cast<qsizetype (*)(const void *)>(value);
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

//  QtTaskTree::Iterator::LazyList::~LazyList()
extern "C" Q_DECL_EXPORT
void ritual_ZN10QtTaskTree8Iterator8LazyListD1Ev(
    QtTaskTree::Iterator::LazyList *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QtTaskTree::Iterator::LazyList, as QMetaType::fromType
//      gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QtTaskTree_Iterator_LazyList() {
  return new QMetaType(QMetaType::fromType<QtTaskTree::Iterator::LazyList>());
}
