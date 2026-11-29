//  Written by dev_tooling.RitualGenerator from the records of
//  QtQuickLayouts/6.12.0/QtQuickLayouts/private/qquickstacklayout_p.h, Qt
//  6.12.0. Changes made here are lost.
#include <QtQuickLayouts/6.12.0/QtQuickLayouts/private/qquicklayoutglobal_p.h>
#include <QtQuickLayouts/QtQuickLayouts>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQuickLayouts/6.12.0/QtQuickLayouts/private/qquickstacklayout_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qstring.h>

//  const QMetaObject *QQuickStackLayoutAttached::metaObject() const
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_ZNK25QQuickStackLayoutAttached10metaObjectEv(
    const QQuickStackLayoutAttached *self) {
  return self->metaObject();
}

//  void *QQuickStackLayoutAttached::qt_metacast(const char *a0)
extern "C" Q_DECL_EXPORT
void *ritual_ZN25QQuickStackLayoutAttached11qt_metacastEPKc(
    QQuickStackLayoutAttached *self,
    const char *a0) {
  return self->qt_metacast(a0);
}

//  int QQuickStackLayoutAttached::qt_metacall(QMetaObject::Call a0, int a1,
//      void **a2)
extern "C" Q_DECL_EXPORT
int ritual_ZN25QQuickStackLayoutAttached11qt_metacallEN11QMetaObject4CallEiPPv(
    QQuickStackLayoutAttached *self,
    QMetaObject::Call a0,
    int a1,
    void **a2) {
  return self->qt_metacall(a0, a1, a2);
}

//  QString QQuickStackLayoutAttached::tr(const char *s, const char *c, int
//      n)
extern "C" Q_DECL_EXPORT
QString *ritual_ZN25QQuickStackLayoutAttached2trEPKcS1_i(
    const char *s,
    const char *c,
    int n) {
  return new QString(QQuickStackLayoutAttached::tr(s, c, n));
}

//  QQuickStackLayoutAttached::QQuickStackLayoutAttached(QObject *object)
extern "C" Q_DECL_EXPORT
QQuickStackLayoutAttached *ritual_ZN25QQuickStackLayoutAttachedC1EP7QObject(
    QObject *object) {
  return new QQuickStackLayoutAttached(object);
}

//  int QQuickStackLayoutAttached::index() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK25QQuickStackLayoutAttached5indexEv(
    const QQuickStackLayoutAttached *self) {
  return self->index();
}

//  void QQuickStackLayoutAttached::setIndex(int index)
extern "C" Q_DECL_EXPORT
void ritual_ZN25QQuickStackLayoutAttached8setIndexEi(
    QQuickStackLayoutAttached *self,
    int index) {
  self->setIndex(index);
}

//  bool QQuickStackLayoutAttached::isCurrentItem() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK25QQuickStackLayoutAttached13isCurrentItemEv(
    const QQuickStackLayoutAttached *self) {
  return self->isCurrentItem();
}

//  void QQuickStackLayoutAttached::setIsCurrentItem(bool isCurrentItem)
extern "C" Q_DECL_EXPORT
void ritual_ZN25QQuickStackLayoutAttached16setIsCurrentItemEb(
    QQuickStackLayoutAttached *self,
    bool isCurrentItem) {
  self->setIsCurrentItem(isCurrentItem);
}

//  QQuickStackLayout *QQuickStackLayoutAttached::layout() const
extern "C" Q_DECL_EXPORT
QQuickStackLayout *ritual_ZNK25QQuickStackLayoutAttached6layoutEv(
    const QQuickStackLayoutAttached *self) {
  return self->layout();
}

//  void QQuickStackLayoutAttached::setLayout(QQuickStackLayout *layout)
extern "C" Q_DECL_EXPORT
void ritual_ZN25QQuickStackLayoutAttached9setLayoutEP17QQuickStackLayout(
    QQuickStackLayoutAttached *self,
    QQuickStackLayout *layout) {
  self->setLayout(layout);
}

//  void QQuickStackLayoutAttached::indexChanged()
extern "C" Q_DECL_EXPORT
void ritual_ZN25QQuickStackLayoutAttached12indexChangedEv(
    QQuickStackLayoutAttached *self) {
  self->indexChanged();
}

//  void QQuickStackLayoutAttached::isCurrentItemChanged()
extern "C" Q_DECL_EXPORT
void ritual_ZN25QQuickStackLayoutAttached20isCurrentItemChangedEv(
    QQuickStackLayoutAttached *self) {
  self->isCurrentItemChanged();
}

//  void QQuickStackLayoutAttached::layoutChanged()
extern "C" Q_DECL_EXPORT
void ritual_ZN25QQuickStackLayoutAttached13layoutChangedEv(
    QQuickStackLayoutAttached *self) {
  self->layoutChanged();
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  reads the data member int QQuickStackLayoutAttached::m_index
extern "C" Q_DECL_EXPORT
int ritual_get_25QQuickStackLayoutAttached7m_index(
    QQuickStackLayoutAttached *self) {
  return self->m_index;
}

//  writes the data member int QQuickStackLayoutAttached::m_index
extern "C" Q_DECL_EXPORT
void ritual_set_25QQuickStackLayoutAttached7m_index(
    QQuickStackLayoutAttached *self,
    int value) {
  self->m_index = value;
}

//  reads the data member bool QQuickStackLayoutAttached::m_isCurrentItem
extern "C" Q_DECL_EXPORT
bool ritual_get_25QQuickStackLayoutAttached15m_isCurrentItem(
    QQuickStackLayoutAttached *self) {
  return self->m_isCurrentItem;
}

//  writes the data member bool QQuickStackLayoutAttached::m_isCurrentItem
extern "C" Q_DECL_EXPORT
void ritual_set_25QQuickStackLayoutAttached15m_isCurrentItem(
    QQuickStackLayoutAttached *self,
    bool value) {
  self->m_isCurrentItem = value;
}

//  reads the data member QQuickStackLayout *
//      QQuickStackLayoutAttached::m_layout
extern "C" Q_DECL_EXPORT
QQuickStackLayout *ritual_get_25QQuickStackLayoutAttached8m_layout(
    QQuickStackLayoutAttached *self) {
  return self->m_layout;
}

//  writes the data member QQuickStackLayout *
//      QQuickStackLayoutAttached::m_layout
extern "C" Q_DECL_EXPORT
void ritual_set_25QQuickStackLayoutAttached8m_layout(
    QQuickStackLayoutAttached *self,
    QQuickStackLayout *value) {
  self->m_layout = value;
}
