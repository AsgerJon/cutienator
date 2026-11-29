//  Written by dev_tooling.RitualGenerator from the records of
//  QtQmlModels/6.12.0/QtQmlModels/private/qqmllistcompositor_p.h, Qt 6.12.0.
//  Changes made here are lost.
#include <QtQmlModels/qtqmlmodelsglobal.h>
#include <QtQmlModels/6.12.0/QtQmlModels/private/qtqmlmodelsglobal_p.h>
#if QT_CONFIG(qml_delegate_model)
#include <QtQmlModels/6.12.0/QtQmlModels/private/qtqmlmodelsglobal_p.h>
#include <QtQmlModels/QtQmlModels>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQmlModels/6.12.0/QtQmlModels/private/qqmllistcompositor_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QQmlListCompositor::Range::Range()
extern "C" Q_DECL_EXPORT
QQmlListCompositor::Range *ritual_ZN18QQmlListCompositor5RangeC1Ev() {
  return new QQmlListCompositor::Range();
}

//  QQmlListCompositor::Range::Range(Range *next, void *list, int index, int
//      count, uint flags)
extern "C" Q_DECL_EXPORT
QQmlListCompositor::Range *ritual_ZN18QQmlListCompositor5RangeC1EPS0_Pviij(
    QQmlListCompositor::Range *next,
    void *list,
    int index,
    int count,
    uint flags) {
  return new QQmlListCompositor::Range(next, list, index, count, flags);
}

//  int QQmlListCompositor::Range::start() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK18QQmlListCompositor5Range5startEv(
    const QQmlListCompositor::Range *self) {
  return self->start();
}

//  int QQmlListCompositor::Range::end() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK18QQmlListCompositor5Range3endEv(
    const QQmlListCompositor::Range *self) {
  return self->end();
}

//  int QQmlListCompositor::Range::groups() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK18QQmlListCompositor5Range6groupsEv(
    const QQmlListCompositor::Range *self) {
  return self->groups();
}

//  bool QQmlListCompositor::Range::inGroup() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK18QQmlListCompositor5Range7inGroupEv(
    const QQmlListCompositor::Range *self) {
  return self->inGroup();
}

//  bool QQmlListCompositor::Range::inCache() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK18QQmlListCompositor5Range7inCacheEv(
    const QQmlListCompositor::Range *self) {
  return self->inCache();
}

//  bool QQmlListCompositor::Range::inGroup(int group) const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK18QQmlListCompositor5Range7inGroupEi(
    const QQmlListCompositor::Range *self,
    int group) {
  return self->inGroup(group);
}

//  bool QQmlListCompositor::Range::isUnresolved() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK18QQmlListCompositor5Range12isUnresolvedEv(
    const QQmlListCompositor::Range *self) {
  return self->isUnresolved();
}

//  bool QQmlListCompositor::Range::prepend() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK18QQmlListCompositor5Range7prependEv(
    const QQmlListCompositor::Range *self) {
  return self->prepend();
}

//  bool QQmlListCompositor::Range::append() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK18QQmlListCompositor5Range6appendEv(
    const QQmlListCompositor::Range *self) {
  return self->append();
}

//  QQmlListCompositor::Range::~Range()
extern "C" Q_DECL_EXPORT
void ritual_ZN18QQmlListCompositor5RangeD1Ev(
    QQmlListCompositor::Range *self) {
  delete self;
}

#endif  // QT_CONFIG(qml_delegate_model)

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#if QT_CONFIG(qml_delegate_model)

//  QQmlListCompositor::Range::Range(const QQmlListCompositor::Range &other)
extern "C" Q_DECL_EXPORT
QQmlListCompositor::Range *ritual_ZN18QQmlListCompositor5RangeC1ERKS0_(
    const QQmlListCompositor::Range *other) {
  return new QQmlListCompositor::Range(*other);
}

//  reads the data member Range * QQmlListCompositor::Range::next
extern "C" Q_DECL_EXPORT
QQmlListCompositor::Range *ritual_get_18QQmlListCompositor5Range4next(
    QQmlListCompositor::Range *self) {
  return self->next;
}

//  writes the data member Range * QQmlListCompositor::Range::next
extern "C" Q_DECL_EXPORT
void ritual_set_18QQmlListCompositor5Range4next(
    QQmlListCompositor::Range *self,
    QQmlListCompositor::Range *value) {
  self->next = value;
}

//  reads the data member Range * QQmlListCompositor::Range::previous
extern "C" Q_DECL_EXPORT
QQmlListCompositor::Range *ritual_get_18QQmlListCompositor5Range8previous(
    QQmlListCompositor::Range *self) {
  return self->previous;
}

//  writes the data member Range * QQmlListCompositor::Range::previous
extern "C" Q_DECL_EXPORT
void ritual_set_18QQmlListCompositor5Range8previous(
    QQmlListCompositor::Range *self,
    QQmlListCompositor::Range *value) {
  self->previous = value;
}

//  reads the data member void * QQmlListCompositor::Range::list
extern "C" Q_DECL_EXPORT
void *ritual_get_18QQmlListCompositor5Range4list(
    QQmlListCompositor::Range *self) {
  return self->list;
}

//  writes the data member void * QQmlListCompositor::Range::list
extern "C" Q_DECL_EXPORT
void ritual_set_18QQmlListCompositor5Range4list(
    QQmlListCompositor::Range *self,
    void *value) {
  self->list = value;
}

//  reads the data member int QQmlListCompositor::Range::index
extern "C" Q_DECL_EXPORT
int ritual_get_18QQmlListCompositor5Range5index(
    QQmlListCompositor::Range *self) {
  return self->index;
}

//  writes the data member int QQmlListCompositor::Range::index
extern "C" Q_DECL_EXPORT
void ritual_set_18QQmlListCompositor5Range5index(
    QQmlListCompositor::Range *self,
    int value) {
  self->index = value;
}

//  reads the data member int QQmlListCompositor::Range::count
extern "C" Q_DECL_EXPORT
int ritual_get_18QQmlListCompositor5Range5count(
    QQmlListCompositor::Range *self) {
  return self->count;
}

//  writes the data member int QQmlListCompositor::Range::count
extern "C" Q_DECL_EXPORT
void ritual_set_18QQmlListCompositor5Range5count(
    QQmlListCompositor::Range *self,
    int value) {
  self->count = value;
}

//  reads the data member uint QQmlListCompositor::Range::flags
extern "C" Q_DECL_EXPORT
uint ritual_get_18QQmlListCompositor5Range5flags(
    QQmlListCompositor::Range *self) {
  return self->flags;
}

//  writes the data member uint QQmlListCompositor::Range::flags
extern "C" Q_DECL_EXPORT
void ritual_set_18QQmlListCompositor5Range5flags(
    QQmlListCompositor::Range *self,
    uint value) {
  self->flags = value;
}

#endif  // QT_CONFIG(qml_delegate_model)
