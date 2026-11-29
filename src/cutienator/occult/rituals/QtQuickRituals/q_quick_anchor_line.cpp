//  Written by dev_tooling.RitualGenerator from the records of
//  QtQuick/6.12.0/QtQuick/private/qquickanchors_p_p.h, Qt 6.12.0. Changes
//  made here are lost.
#include <QtQuick/6.12.0/QtQuick/private/qtquickglobal_p.h>
#include <QtQuick/QtQuick>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQuick/6.12.0/QtQuick/private/qquickanchors_p_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  void QQuickAnchorLine::qt_qmlMarker_anonymous()
extern "C" Q_DECL_EXPORT
void ritual_ZN16QQuickAnchorLine22qt_qmlMarker_anonymousEv(
    QQuickAnchorLine *self) {
  self->qt_qmlMarker_anonymous();
}

//  QQuickAnchorLine::QQuickAnchorLine()
extern "C" Q_DECL_EXPORT
QQuickAnchorLine *ritual_ZN16QQuickAnchorLineC1Ev() {
  return new QQuickAnchorLine();
}

//  QQuickAnchorLine::QQuickAnchorLine(QQuickItem *i, QQuickAnchors::Anchor
//      l)
extern "C" Q_DECL_EXPORT
QQuickAnchorLine *ritual_ZN16QQuickAnchorLineC1EP10QQuickItemN13QQuickAnchors6AnchorE(
    QQuickItem *i,
    QQuickAnchors::Anchor l) {
  return new QQuickAnchorLine(i, l);
}

//  QQuickAnchorLine::QQuickAnchorLine(QQuickItem *i, uint l)
extern "C" Q_DECL_EXPORT
QQuickAnchorLine *ritual_ZN16QQuickAnchorLineC1EP10QQuickItemj(
    QQuickItem *i,
    uint l) {
  return new QQuickAnchorLine(i, l);
}

//  QQuickAnchorLine::~QQuickAnchorLine()
extern "C" Q_DECL_EXPORT
void ritual_ZN16QQuickAnchorLineD1Ev(QQuickAnchorLine *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QQuickAnchorLine::QQuickAnchorLine(const QQuickAnchorLine &other)
extern "C" Q_DECL_EXPORT
QQuickAnchorLine *ritual_ZN16QQuickAnchorLineC1ERKS_(
    const QQuickAnchorLine *other) {
  return new QQuickAnchorLine(*other);
}

//  reads the data member QQuickItem * QQuickAnchorLine::item
extern "C" Q_DECL_EXPORT
QQuickItem *ritual_get_16QQuickAnchorLine4item(QQuickAnchorLine *self) {
  return self->item;
}

//  writes the data member QQuickItem * QQuickAnchorLine::item
extern "C" Q_DECL_EXPORT
void ritual_set_16QQuickAnchorLine4item(
    QQuickAnchorLine *self,
    QQuickItem *value) {
  self->item = value;
}

//  reads the data member QQuickAnchors::Anchor QQuickAnchorLine::anchorLine
extern "C" Q_DECL_EXPORT
QQuickAnchors::Anchor ritual_get_16QQuickAnchorLine10anchorLine(
    QQuickAnchorLine *self) {
  return self->anchorLine;
}

//  writes the data member QQuickAnchors::Anchor QQuickAnchorLine::anchorLine
extern "C" Q_DECL_EXPORT
void ritual_set_16QQuickAnchorLine10anchorLine(
    QQuickAnchorLine *self,
    QQuickAnchors::Anchor value) {
  self->anchorLine = value;
}
