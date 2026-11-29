//  Written by dev_tooling.RitualGenerator from the records of
//  QtQuick/6.12.0/QtQuick/private/qsgadaptationlayer_p.h, Qt 6.12.0. Changes
//  made here are lost.
#include <QtQuick/6.12.0/QtQuick/private/qtquickglobal_p.h>
#include <QtQuick/QtQuick>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQuick/6.12.0/QtQuick/private/qsgadaptationlayer_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QSGDistanceFieldGlyphConsumer::~QSGDistanceFieldGlyphConsumer()
extern "C" Q_DECL_EXPORT
void ritual_ZN29QSGDistanceFieldGlyphConsumerD1Ev(
    QSGDistanceFieldGlyphConsumer *self) {
  delete self;
}

//  void QSGDistanceFieldGlyphConsumer::invalidateGlyphs(const QList<quint32>
//      &glyphs)
extern "C" Q_DECL_EXPORT
void ritual_ZN29QSGDistanceFieldGlyphConsumer16invalidateGlyphsERK5QListIjE(
    QSGDistanceFieldGlyphConsumer *self,
    const QList<quint32> *glyphs) {
  self->invalidateGlyphs(*glyphs);
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtQml/QtQml>
#include <QtQml/6.12.0/QtQml/private/qintrusivelist_p.h>

//  reads the data member QIntrusiveListNode
//      QSGDistanceFieldGlyphConsumer::node
extern "C" Q_DECL_EXPORT
QIntrusiveListNode *ritual_get_29QSGDistanceFieldGlyphConsumer4node(
    QSGDistanceFieldGlyphConsumer *self) {
  return &self->node;
}

//  writes the data member QIntrusiveListNode
//      QSGDistanceFieldGlyphConsumer::node
extern "C" Q_DECL_EXPORT
void ritual_set_29QSGDistanceFieldGlyphConsumer4node(
    QSGDistanceFieldGlyphConsumer *self,
    const QIntrusiveListNode *value) {
  self->node = *value;
}
