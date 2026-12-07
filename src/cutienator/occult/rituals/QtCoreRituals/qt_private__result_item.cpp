//  Written by dev_tooling.RitualGenerator from the records of
//  QtCore/qresultstore.h, Qt 6.12.0. Changes made here are lost.
#include <QtCore/qglobal.h>
#if QT_CONFIG(future)
#if QT_CONFIG(future)
#include <QtCore/qresultstore.h>

//  QtPrivate::ResultItem::ResultItem(const void *_result, int _count)
extern "C" Q_DECL_EXPORT
QtPrivate::ResultItem *ritual_ZN9QtPrivate10ResultItemC1EPKvi(
    const void *_result,
    int _count) {
  return new QtPrivate::ResultItem(_result, _count);
}

//  QtPrivate::ResultItem::ResultItem(const void *_result)
extern "C" Q_DECL_EXPORT
QtPrivate::ResultItem *ritual_ZN9QtPrivate10ResultItemC1EPKv(
    const void *_result) {
  return new QtPrivate::ResultItem(_result);
}

//  QtPrivate::ResultItem::ResultItem()
extern "C" Q_DECL_EXPORT
QtPrivate::ResultItem *ritual_ZN9QtPrivate10ResultItemC1Ev() {
  return new QtPrivate::ResultItem();
}

//  bool QtPrivate::ResultItem::isValid() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK9QtPrivate10ResultItem7isValidEv(
    const QtPrivate::ResultItem *self) {
  return self->isValid();
}

//  bool QtPrivate::ResultItem::isVector() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK9QtPrivate10ResultItem8isVectorEv(
    const QtPrivate::ResultItem *self) {
  return self->isVector();
}

//  int QtPrivate::ResultItem::count() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK9QtPrivate10ResultItem5countEv(
    const QtPrivate::ResultItem *self) {
  return self->count();
}

//  QtPrivate::ResultItem::~ResultItem()
extern "C" Q_DECL_EXPORT
void ritual_ZN9QtPrivate10ResultItemD1Ev(QtPrivate::ResultItem *self) {
  delete self;
}

#endif  // QT_CONFIG(future)
#endif  // QT_CONFIG(future)

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#if QT_CONFIG(future)
#if QT_CONFIG(future)

//  QtPrivate::ResultItem::ResultItem(const QtPrivate::ResultItem &other)
extern "C" Q_DECL_EXPORT
QtPrivate::ResultItem *ritual_ZN9QtPrivate10ResultItemC1ERKS0_(
    const QtPrivate::ResultItem *other) {
  return new QtPrivate::ResultItem(*other);
}

//  reads the data member int QtPrivate::ResultItem::m_count
extern "C" Q_DECL_EXPORT
int ritual_get_9QtPrivate10ResultItem7m_count(QtPrivate::ResultItem *self) {
  return self->m_count;
}

//  writes the data member int QtPrivate::ResultItem::m_count
extern "C" Q_DECL_EXPORT
void ritual_set_9QtPrivate10ResultItem7m_count(
    QtPrivate::ResultItem *self,
    int value) {
  self->m_count = value;
}

//  reads the data member const void * QtPrivate::ResultItem::result
extern "C" Q_DECL_EXPORT
const void *ritual_get_9QtPrivate10ResultItem6result(
    QtPrivate::ResultItem *self) {
  return self->result;
}

//  writes the data member const void * QtPrivate::ResultItem::result
extern "C" Q_DECL_EXPORT
void ritual_set_9QtPrivate10ResultItem6result(
    QtPrivate::ResultItem *self,
    const void *value) {
  self->result = value;
}

#endif  // QT_CONFIG(future)
#endif  // QT_CONFIG(future)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

#if QT_CONFIG(future)
#if QT_CONFIG(future)

//  the QMetaType of QtPrivate::ResultItem, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QtPrivate_ResultItem() {
  return new QMetaType(QMetaType::fromType<QtPrivate::ResultItem>());
}

#endif  // QT_CONFIG(future)
#endif  // QT_CONFIG(future)
