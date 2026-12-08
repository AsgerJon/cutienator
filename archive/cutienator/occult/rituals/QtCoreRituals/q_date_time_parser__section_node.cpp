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
#include <QtCore/qstring.h>

//  QDateTimeParser::SectionNode::SectionNode(Section tp, int ps, int ct, int
//      zs)
extern "C" Q_DECL_EXPORT
QDateTimeParser::SectionNode *ritual_ZN15QDateTimeParser11SectionNodeC1ENS_7SectionEiii(
    QDateTimeParser::Section tp,
    int ps,
    int ct,
    int zs) {
  return new QDateTimeParser::SectionNode(tp, ps, ct, zs);
}

//  QString QDateTimeParser::SectionNode::name(Section s)
extern "C" Q_DECL_EXPORT
QString *ritual_ZN15QDateTimeParser11SectionNode4nameENS_7SectionE(
    QDateTimeParser::Section s) {
  return new QString(QDateTimeParser::SectionNode::name(s));
}

//  QString QDateTimeParser::SectionNode::name() const
extern "C" Q_DECL_EXPORT
QString *ritual_ZNK15QDateTimeParser11SectionNode4nameEv(
    const QDateTimeParser::SectionNode *self) {
  return new QString(self->name());
}

//  QString QDateTimeParser::SectionNode::format() const
extern "C" Q_DECL_EXPORT
QString *ritual_ZNK15QDateTimeParser11SectionNode6formatEv(
    const QDateTimeParser::SectionNode *self) {
  return new QString(self->format());
}

//  int QDateTimeParser::SectionNode::maxChange() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK15QDateTimeParser11SectionNode9maxChangeEv(
    const QDateTimeParser::SectionNode *self) {
  return self->maxChange();
}

//  QDateTimeParser::SectionNode::~SectionNode()
extern "C" Q_DECL_EXPORT
void ritual_ZN15QDateTimeParser11SectionNodeD1Ev(
    QDateTimeParser::SectionNode *self) {
  delete self;
}

#endif  // QT_CONFIG(datetimeparser)
#endif  // QT_CONFIG(datetimeparser)

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#if QT_CONFIG(datetimeparser)
#if QT_CONFIG(datetimeparser)
#include <QtCore/qlist.h>

//  QDateTimeParser::SectionNode::SectionNode(const
//      QDateTimeParser::SectionNode &other)
extern "C" Q_DECL_EXPORT
QDateTimeParser::SectionNode *ritual_ZN15QDateTimeParser11SectionNodeC1ERKS0_(
    const QDateTimeParser::SectionNode *other) {
  return new QDateTimeParser::SectionNode(*other);
}

//  reads the data member Section QDateTimeParser::SectionNode::type
extern "C" Q_DECL_EXPORT
QDateTimeParser::Section ritual_get_15QDateTimeParser11SectionNode4type(
    QDateTimeParser::SectionNode *self) {
  return self->type;
}

//  writes the data member Section QDateTimeParser::SectionNode::type
extern "C" Q_DECL_EXPORT
void ritual_set_15QDateTimeParser11SectionNode4type(
    QDateTimeParser::SectionNode *self,
    QDateTimeParser::Section value) {
  self->type = value;
}

//  reads the data member int QDateTimeParser::SectionNode::pos
extern "C" Q_DECL_EXPORT
int ritual_get_15QDateTimeParser11SectionNode3pos(
    QDateTimeParser::SectionNode *self) {
  return self->pos;
}

//  writes the data member int QDateTimeParser::SectionNode::pos
extern "C" Q_DECL_EXPORT
void ritual_set_15QDateTimeParser11SectionNode3pos(
    QDateTimeParser::SectionNode *self,
    int value) {
  self->pos = value;
}

//  reads the data member int QDateTimeParser::SectionNode::count
extern "C" Q_DECL_EXPORT
int ritual_get_15QDateTimeParser11SectionNode5count(
    QDateTimeParser::SectionNode *self) {
  return self->count;
}

//  writes the data member int QDateTimeParser::SectionNode::count
extern "C" Q_DECL_EXPORT
void ritual_set_15QDateTimeParser11SectionNode5count(
    QDateTimeParser::SectionNode *self,
    int value) {
  self->count = value;
}

//  reads the data member int QDateTimeParser::SectionNode::zeroesAdded
extern "C" Q_DECL_EXPORT
int ritual_get_15QDateTimeParser11SectionNode11zeroesAdded(
    QDateTimeParser::SectionNode *self) {
  return self->zeroesAdded;
}

//  writes the data member int QDateTimeParser::SectionNode::zeroesAdded
extern "C" Q_DECL_EXPORT
void ritual_set_15QDateTimeParser11SectionNode11zeroesAdded(
    QDateTimeParser::SectionNode *self,
    int value) {
  self->zeroesAdded = value;
}

//  QList<QDateTimeParser::SectionNode>::QList()
extern "C" Q_DECL_EXPORT
QList<QDateTimeParser::SectionNode> *ritual_list_make_QDateTimeParser__SectionNode() {
  return new QList<QDateTimeParser::SectionNode>();
}

//  void QList<QDateTimeParser::SectionNode>::append(const
//      QDateTimeParser::SectionNode &value)
extern "C" Q_DECL_EXPORT
void ritual_list_add_QDateTimeParser__SectionNode(
    QList<QDateTimeParser::SectionNode> *self,
    const QDateTimeParser::SectionNode *element) {
  self->append(*element);
}

//  qsizetype QList<QDateTimeParser::SectionNode>::size() const
extern "C" Q_DECL_EXPORT
long long ritual_list_size_QDateTimeParser__SectionNode(
    const QList<QDateTimeParser::SectionNode> *self) {
  return self->size();
}

//  const QDateTimeParser::SectionNode
//      &QList<QDateTimeParser::SectionNode>::at(qsizetype i) const
extern "C" Q_DECL_EXPORT
QDateTimeParser::SectionNode *ritual_list_at_QDateTimeParser__SectionNode(
    const QList<QDateTimeParser::SectionNode> *self,
    long long index) {
  return new QDateTimeParser::SectionNode(self->at(index));
}

//  QList<QDateTimeParser::SectionNode>::~QList()
extern "C" Q_DECL_EXPORT
void ritual_list_drop_QDateTimeParser__SectionNode(
    QList<QDateTimeParser::SectionNode> *self) {
  delete self;
}

#endif  // QT_CONFIG(datetimeparser)
#endif  // QT_CONFIG(datetimeparser)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

#if QT_CONFIG(datetimeparser)
#if QT_CONFIG(datetimeparser)

//  the QMetaType of QDateTimeParser::SectionNode, as QMetaType::fromType
//      gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QDateTimeParser_SectionNode() {
  return new QMetaType(QMetaType::fromType<QDateTimeParser::SectionNode>());
}

//  the QMetaType of QList<QDateTimeParser::SectionNode>, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_list_meta_type_QDateTimeParser__SectionNode() {
  return new QMetaType(QMetaType::fromType<QList<QDateTimeParser::SectionNode>>());
}

//  the QMetaSequence of QList<QDateTimeParser::SectionNode>, as
//      QMetaSequence::fromContainer gives it
extern "C" Q_DECL_EXPORT
QMetaSequence *ritual_list_meta_sequence_QDateTimeParser__SectionNode() {
  return new QMetaSequence(QMetaSequence::fromContainer<QList<QDateTimeParser::SectionNode>>());
}

#endif  // QT_CONFIG(datetimeparser)
#endif  // QT_CONFIG(datetimeparser)
