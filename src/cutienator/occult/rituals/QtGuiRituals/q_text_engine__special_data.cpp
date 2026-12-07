//  Written by dev_tooling.RitualGenerator from the records of
//  QtGui/6.12.0/QtGui/private/qtextengine_p.h, Qt 6.12.0. Changes made here
//  are lost.
#include <QtGui/private/qtguiglobal_p.h>
#include <QtGui/QtGui>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtGui/private/qtextengine_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qstring.h>
#include <QtGui/qtextlayout.h>
#include <QtGui/qtextformat.h>
#include <QtCore/qlist.h>

//  QTextEngine::SpecialData::SpecialData()
extern "C" Q_DECL_EXPORT
QTextEngine::SpecialData *ritual_ZN11QTextEngine11SpecialDataC1Ev() {
  return new QTextEngine::SpecialData();
}

//  reads the data member int QTextEngine::SpecialData::preeditPosition
extern "C" Q_DECL_EXPORT
int ritual_get_11QTextEngine11SpecialData15preeditPosition(
    QTextEngine::SpecialData *self) {
  return self->preeditPosition;
}

//  writes the data member int QTextEngine::SpecialData::preeditPosition
extern "C" Q_DECL_EXPORT
void ritual_set_11QTextEngine11SpecialData15preeditPosition(
    QTextEngine::SpecialData *self,
    int value) {
  self->preeditPosition = value;
}

//  reads the data member QString QTextEngine::SpecialData::preeditText
extern "C" Q_DECL_EXPORT
QString *ritual_get_11QTextEngine11SpecialData11preeditText(
    QTextEngine::SpecialData *self) {
  return new QString(self->preeditText);
}

//  writes the data member QString QTextEngine::SpecialData::preeditText
extern "C" Q_DECL_EXPORT
void ritual_set_11QTextEngine11SpecialData11preeditText(
    QTextEngine::SpecialData *self,
    const QString *value) {
  self->preeditText = *value;
}

//  reads the data member QList<QTextLayout::FormatRange>
//      QTextEngine::SpecialData::formats
extern "C" Q_DECL_EXPORT
QList<QTextLayout::FormatRange> *ritual_get_11QTextEngine11SpecialData7formats(
    QTextEngine::SpecialData *self) {
  return &self->formats;
}

//  writes the data member QList<QTextLayout::FormatRange>
//      QTextEngine::SpecialData::formats
extern "C" Q_DECL_EXPORT
void ritual_set_11QTextEngine11SpecialData7formats(
    QTextEngine::SpecialData *self,
    const QList<QTextLayout::FormatRange> *value) {
  self->formats = *value;
}

//  reads the data member QList<QTextCharFormat>
//      QTextEngine::SpecialData::resolvedFormats
extern "C" Q_DECL_EXPORT
QList<QTextCharFormat> *ritual_get_11QTextEngine11SpecialData15resolvedFormats(
    QTextEngine::SpecialData *self) {
  return &self->resolvedFormats;
}

//  writes the data member QList<QTextCharFormat>
//      QTextEngine::SpecialData::resolvedFormats
extern "C" Q_DECL_EXPORT
void ritual_set_11QTextEngine11SpecialData15resolvedFormats(
    QTextEngine::SpecialData *self,
    const QList<QTextCharFormat> *value) {
  self->resolvedFormats = *value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QTextEngine::SpecialData, as QMetaType::fromType gives
//      it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QTextEngine_SpecialData() {
  return new QMetaType(QMetaType::fromType<QTextEngine::SpecialData>());
}
