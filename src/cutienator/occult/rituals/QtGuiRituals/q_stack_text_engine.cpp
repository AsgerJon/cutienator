//  Written by dev_tooling.RitualGenerator from the records of
//  QtGui/6.12.0/QtGui/private/qtextengine_p.h, Qt 6.12.0. Changes made here
//  are lost.
#include <QtGui/6.12.0/QtGui/private/qtguiglobal_p.h>
#include <QtGui/QtGui>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtGui/6.12.0/QtGui/private/qtextengine_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qstring.h>
#include <QtGui/qfont.h>

//  QStackTextEngine::QStackTextEngine(const QString &string, const QFont &f)
extern "C" Q_DECL_EXPORT
QStackTextEngine *ritual_ZN16QStackTextEngineC1ERK7QStringRK5QFont(
    const QString *string,
    const QFont *f) {
  return new QStackTextEngine(*string, *f);
}

//  QStackTextEngine::~QStackTextEngine()
extern "C" Q_DECL_EXPORT
void ritual_ZN16QStackTextEngineD1Ev(QStackTextEngine *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QStackTextEngine::QStackTextEngine(const QStackTextEngine &other)
extern "C" Q_DECL_EXPORT
QStackTextEngine *ritual_ZN16QStackTextEngineC1ERKS_(
    const QStackTextEngine *other) {
  return new QStackTextEngine(*other);
}

//  reads the data member LayoutData QStackTextEngine::_layoutData
extern "C" Q_DECL_EXPORT
QTextEngine::LayoutData *ritual_get_16QStackTextEngine11_layoutData(
    QStackTextEngine *self) {
  return &self->_layoutData;
}

//  writes the data member LayoutData QStackTextEngine::_layoutData
extern "C" Q_DECL_EXPORT
void ritual_set_16QStackTextEngine11_layoutData(
    QStackTextEngine *self,
    const QTextEngine::LayoutData *value) {
  self->_layoutData = *value;
}
