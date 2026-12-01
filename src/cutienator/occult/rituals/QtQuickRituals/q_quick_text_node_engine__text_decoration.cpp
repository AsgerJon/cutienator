//  Written by dev_tooling.RitualGenerator from the records of
//  QtQuick/6.12.0/QtQuick/private/qquicktextnodeengine_p.h, Qt 6.12.0.
//  Changes made here are lost.
#include <QtQuick/6.12.0/QtQuick/private/qtquickglobal_p.h>
#include <QtQuick/QtQuick>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQuick/6.12.0/QtQuick/private/qquicktextnodeengine_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qrect.h>
#include <QtGui/qcolor.h>

//  QQuickTextNodeEngine::TextDecoration::TextDecoration()
extern "C" Q_DECL_EXPORT
QQuickTextNodeEngine::TextDecoration *ritual_ZN20QQuickTextNodeEngine14TextDecorationC1Ev() {
  return new QQuickTextNodeEngine::TextDecoration();
}

//  QQuickTextNodeEngine::TextDecoration::TextDecoration(const SelectionState
//      &s, const QRectF &r, const QColor &c, QTextCharFormat::UnderlineStyle
//      us)
extern "C" Q_DECL_EXPORT
QQuickTextNodeEngine::TextDecoration *ritual_ZN20QQuickTextNodeEngine14TextDecorationC1ERKNS_14SelectionStateERK6QRectFRK6QColorN15QTextCharFormat14UnderlineStyleE(
    const QQuickTextNodeEngine::SelectionState *s,
    const QRectF *r,
    const QColor *c,
    QTextCharFormat::UnderlineStyle us) {
  return new QQuickTextNodeEngine::TextDecoration(*s, *r, *c, us);
}

//  reads the data member SelectionState
//      QQuickTextNodeEngine::TextDecoration::selectionState
extern "C" Q_DECL_EXPORT
QQuickTextNodeEngine::SelectionState ritual_get_20QQuickTextNodeEngine14TextDecoration14selectionState(
    QQuickTextNodeEngine::TextDecoration *self) {
  return self->selectionState;
}

//  writes the data member SelectionState
//      QQuickTextNodeEngine::TextDecoration::selectionState
extern "C" Q_DECL_EXPORT
void ritual_set_20QQuickTextNodeEngine14TextDecoration14selectionState(
    QQuickTextNodeEngine::TextDecoration *self,
    QQuickTextNodeEngine::SelectionState value) {
  self->selectionState = value;
}

//  reads the data member QTextCharFormat::UnderlineStyle
//      QQuickTextNodeEngine::TextDecoration::underlineStyle
extern "C" Q_DECL_EXPORT
QTextCharFormat::UnderlineStyle ritual_get_20QQuickTextNodeEngine14TextDecoration14underlineStyle(
    QQuickTextNodeEngine::TextDecoration *self) {
  return self->underlineStyle;
}

//  writes the data member QTextCharFormat::UnderlineStyle
//      QQuickTextNodeEngine::TextDecoration::underlineStyle
extern "C" Q_DECL_EXPORT
void ritual_set_20QQuickTextNodeEngine14TextDecoration14underlineStyle(
    QQuickTextNodeEngine::TextDecoration *self,
    QTextCharFormat::UnderlineStyle value) {
  self->underlineStyle = value;
}

//  reads the data member QRectF QQuickTextNodeEngine::TextDecoration::rect
extern "C" Q_DECL_EXPORT
QRectF *ritual_get_20QQuickTextNodeEngine14TextDecoration4rect(
    QQuickTextNodeEngine::TextDecoration *self) {
  return &self->rect;
}

//  writes the data member QRectF QQuickTextNodeEngine::TextDecoration::rect
extern "C" Q_DECL_EXPORT
void ritual_set_20QQuickTextNodeEngine14TextDecoration4rect(
    QQuickTextNodeEngine::TextDecoration *self,
    const QRectF *value) {
  self->rect = *value;
}

//  reads the data member QColor QQuickTextNodeEngine::TextDecoration::color
extern "C" Q_DECL_EXPORT
QColor *ritual_get_20QQuickTextNodeEngine14TextDecoration5color(
    QQuickTextNodeEngine::TextDecoration *self) {
  return &self->color;
}

//  writes the data member QColor QQuickTextNodeEngine::TextDecoration::color
extern "C" Q_DECL_EXPORT
void ritual_set_20QQuickTextNodeEngine14TextDecoration5color(
    QQuickTextNodeEngine::TextDecoration *self,
    const QColor *value) {
  self->color = *value;
}
