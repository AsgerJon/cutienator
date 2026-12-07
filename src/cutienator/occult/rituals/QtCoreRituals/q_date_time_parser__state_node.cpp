//  Written by dev_tooling.RitualGenerator from the records of
//  QtCore/6.12.0/QtCore/private/qdatetimeparser_p.h, Qt 6.12.0. Changes made
//  here are lost.
#include <QtCore/qglobal.h>
#include <QtCore/private/qglobal_p.h>
#if QT_CONFIG(datetimeparser)
#if QT_CONFIG(datetimeparser)
#include <QtCore/private/qglobal_p.h>
#include <QtCore/QtCore>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/private/qdatetimeparser_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qdatetime.h>

//  QDateTimeParser::StateNode::StateNode()
extern "C" Q_DECL_EXPORT
QDateTimeParser::StateNode *ritual_ZN15QDateTimeParser9StateNodeC1Ev() {
  return new QDateTimeParser::StateNode();
}

//  QDateTimeParser::StateNode::StateNode(const QDateTime &val, State ok, int
//      pad, bool bad)
extern "C" Q_DECL_EXPORT
QDateTimeParser::StateNode *ritual_ZN15QDateTimeParser9StateNodeC1ERK9QDateTimeNS_5StateEib(
    const QDateTime *val,
    QDateTimeParser::State ok,
    int pad,
    bool bad) {
  return new QDateTimeParser::StateNode(*val, ok, pad, bad);
}

//  QDateTimeParser::StateNode::~StateNode()
extern "C" Q_DECL_EXPORT
void ritual_ZN15QDateTimeParser9StateNodeD1Ev(
    QDateTimeParser::StateNode *self) {
  delete self;
}

#endif  // QT_CONFIG(datetimeparser)
#endif  // QT_CONFIG(datetimeparser)

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#if QT_CONFIG(datetimeparser)
#if QT_CONFIG(datetimeparser)

//  QDateTimeParser::StateNode::StateNode(const QDateTimeParser::StateNode
//      &other)
extern "C" Q_DECL_EXPORT
QDateTimeParser::StateNode *ritual_ZN15QDateTimeParser9StateNodeC1ERKS0_(
    const QDateTimeParser::StateNode *other) {
  return new QDateTimeParser::StateNode(*other);
}

//  reads the data member QDateTime QDateTimeParser::StateNode::value
extern "C" Q_DECL_EXPORT
QDateTime *ritual_get_15QDateTimeParser9StateNode5value(
    QDateTimeParser::StateNode *self) {
  return &self->value;
}

//  writes the data member QDateTime QDateTimeParser::StateNode::value
extern "C" Q_DECL_EXPORT
void ritual_set_15QDateTimeParser9StateNode5value(
    QDateTimeParser::StateNode *self,
    const QDateTime *value) {
  self->value = *value;
}

//  reads the data member State QDateTimeParser::StateNode::state
extern "C" Q_DECL_EXPORT
QDateTimeParser::State ritual_get_15QDateTimeParser9StateNode5state(
    QDateTimeParser::StateNode *self) {
  return self->state;
}

//  writes the data member State QDateTimeParser::StateNode::state
extern "C" Q_DECL_EXPORT
void ritual_set_15QDateTimeParser9StateNode5state(
    QDateTimeParser::StateNode *self,
    QDateTimeParser::State value) {
  self->state = value;
}

//  reads the data member int QDateTimeParser::StateNode::padded
extern "C" Q_DECL_EXPORT
int ritual_get_15QDateTimeParser9StateNode6padded(
    QDateTimeParser::StateNode *self) {
  return self->padded;
}

//  writes the data member int QDateTimeParser::StateNode::padded
extern "C" Q_DECL_EXPORT
void ritual_set_15QDateTimeParser9StateNode6padded(
    QDateTimeParser::StateNode *self,
    int value) {
  self->padded = value;
}

//  reads the data member bool QDateTimeParser::StateNode::conflicts
extern "C" Q_DECL_EXPORT
bool ritual_get_15QDateTimeParser9StateNode9conflicts(
    QDateTimeParser::StateNode *self) {
  return self->conflicts;
}

//  writes the data member bool QDateTimeParser::StateNode::conflicts
extern "C" Q_DECL_EXPORT
void ritual_set_15QDateTimeParser9StateNode9conflicts(
    QDateTimeParser::StateNode *self,
    bool value) {
  self->conflicts = value;
}

#endif  // QT_CONFIG(datetimeparser)
#endif  // QT_CONFIG(datetimeparser)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

#if QT_CONFIG(datetimeparser)
#if QT_CONFIG(datetimeparser)

//  the QMetaType of QDateTimeParser::StateNode, as QMetaType::fromType gives
//      it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QDateTimeParser_StateNode() {
  return new QMetaType(QMetaType::fromType<QDateTimeParser::StateNode>());
}

#endif  // QT_CONFIG(datetimeparser)
#endif  // QT_CONFIG(datetimeparser)
