//  Written by dev_tooling.RitualGenerator from the records of
//  QtQuick/6.12.0/QtQuick/private/qquicktext_p_p.h, Qt 6.12.0. Changes made
//  here are lost.
#include <QtQuick/6.12.0/QtQuick/private/qtquickglobal_p.h>
#include <QtQuick/QtQuick>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQuick/6.12.0/QtQuick/private/qquicktext_p_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QQuickTextPrivate::LinkDesc::~LinkDesc()
extern "C" Q_DECL_EXPORT
void ritual_ZN17QQuickTextPrivate8LinkDescD1Ev(
    QQuickTextPrivate::LinkDesc *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtCore/qstring.h>
#include <QtCore/qrect.h>
#include <QtCore/qlist.h>

//  QQuickTextPrivate::LinkDesc::LinkDesc()
extern "C" Q_DECL_EXPORT
QQuickTextPrivate::LinkDesc *ritual_ZN17QQuickTextPrivate8LinkDescC1Ev() {
  return new QQuickTextPrivate::LinkDesc();
}

//  QQuickTextPrivate::LinkDesc::LinkDesc(const QQuickTextPrivate::LinkDesc
//      &other)
extern "C" Q_DECL_EXPORT
QQuickTextPrivate::LinkDesc *ritual_ZN17QQuickTextPrivate8LinkDescC1ERKS0_(
    const QQuickTextPrivate::LinkDesc *other) {
  return new QQuickTextPrivate::LinkDesc(*other);
}

//  reads the data member QString QQuickTextPrivate::LinkDesc::m_anchor
extern "C" Q_DECL_EXPORT
QString *ritual_get_17QQuickTextPrivate8LinkDesc8m_anchor(
    QQuickTextPrivate::LinkDesc *self) {
  return new QString(self->m_anchor);
}

//  writes the data member QString QQuickTextPrivate::LinkDesc::m_anchor
extern "C" Q_DECL_EXPORT
void ritual_set_17QQuickTextPrivate8LinkDesc8m_anchor(
    QQuickTextPrivate::LinkDesc *self,
    const QString *value) {
  self->m_anchor = *value;
}

//  reads the data member QString QQuickTextPrivate::LinkDesc::m_anchorTarget
extern "C" Q_DECL_EXPORT
QString *ritual_get_17QQuickTextPrivate8LinkDesc14m_anchorTarget(
    QQuickTextPrivate::LinkDesc *self) {
  return new QString(self->m_anchorTarget);
}

//  writes the data member QString
//      QQuickTextPrivate::LinkDesc::m_anchorTarget
extern "C" Q_DECL_EXPORT
void ritual_set_17QQuickTextPrivate8LinkDesc14m_anchorTarget(
    QQuickTextPrivate::LinkDesc *self,
    const QString *value) {
  self->m_anchorTarget = *value;
}

//  reads the data member int QQuickTextPrivate::LinkDesc::m_startIndex
extern "C" Q_DECL_EXPORT
int ritual_get_17QQuickTextPrivate8LinkDesc12m_startIndex(
    QQuickTextPrivate::LinkDesc *self) {
  return self->m_startIndex;
}

//  writes the data member int QQuickTextPrivate::LinkDesc::m_startIndex
extern "C" Q_DECL_EXPORT
void ritual_set_17QQuickTextPrivate8LinkDesc12m_startIndex(
    QQuickTextPrivate::LinkDesc *self,
    int value) {
  self->m_startIndex = value;
}

//  reads the data member int QQuickTextPrivate::LinkDesc::m_endIndex
extern "C" Q_DECL_EXPORT
int ritual_get_17QQuickTextPrivate8LinkDesc10m_endIndex(
    QQuickTextPrivate::LinkDesc *self) {
  return self->m_endIndex;
}

//  writes the data member int QQuickTextPrivate::LinkDesc::m_endIndex
extern "C" Q_DECL_EXPORT
void ritual_set_17QQuickTextPrivate8LinkDesc10m_endIndex(
    QQuickTextPrivate::LinkDesc *self,
    int value) {
  self->m_endIndex = value;
}

//  reads the data member QRect QQuickTextPrivate::LinkDesc::rect
extern "C" Q_DECL_EXPORT
QRect *ritual_get_17QQuickTextPrivate8LinkDesc4rect(
    QQuickTextPrivate::LinkDesc *self) {
  return &self->rect;
}

//  writes the data member QRect QQuickTextPrivate::LinkDesc::rect
extern "C" Q_DECL_EXPORT
void ritual_set_17QQuickTextPrivate8LinkDesc4rect(
    QQuickTextPrivate::LinkDesc *self,
    const QRect *value) {
  self->rect = *value;
}

//  QList<QQuickTextPrivate::LinkDesc>::QList()
extern "C" Q_DECL_EXPORT
QList<QQuickTextPrivate::LinkDesc> *ritual_list_make_QQuickTextPrivate__LinkDesc() {
  return new QList<QQuickTextPrivate::LinkDesc>();
}

//  void QList<QQuickTextPrivate::LinkDesc>::append(const
//      QQuickTextPrivate::LinkDesc &value)
extern "C" Q_DECL_EXPORT
void ritual_list_add_QQuickTextPrivate__LinkDesc(
    QList<QQuickTextPrivate::LinkDesc> *self,
    const QQuickTextPrivate::LinkDesc *element) {
  self->append(*element);
}

//  qsizetype QList<QQuickTextPrivate::LinkDesc>::size() const
extern "C" Q_DECL_EXPORT
long long ritual_list_size_QQuickTextPrivate__LinkDesc(
    const QList<QQuickTextPrivate::LinkDesc> *self) {
  return self->size();
}

//  const QQuickTextPrivate::LinkDesc
//      &QList<QQuickTextPrivate::LinkDesc>::at(qsizetype i) const
extern "C" Q_DECL_EXPORT
QQuickTextPrivate::LinkDesc *ritual_list_at_QQuickTextPrivate__LinkDesc(
    const QList<QQuickTextPrivate::LinkDesc> *self,
    long long index) {
  return new QQuickTextPrivate::LinkDesc(self->at(index));
}

//  QList<QQuickTextPrivate::LinkDesc>::~QList()
extern "C" Q_DECL_EXPORT
void ritual_list_drop_QQuickTextPrivate__LinkDesc(
    QList<QQuickTextPrivate::LinkDesc> *self) {
  delete self;
}
