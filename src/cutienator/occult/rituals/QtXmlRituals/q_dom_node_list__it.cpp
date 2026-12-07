//  Written by dev_tooling.RitualGenerator from the records of QtXml/qdom.h,
//  Qt 6.12.0. Changes made here are lost.
#include <QtXml/qtxmlglobal.h>
#if QT_CONFIG(dom)
#if QT_CONFIG(dom)
#include <QtXml/qdom.h>
#include <QtXml/QDomNodeList>

//  QDomNodeList::It::It(const QDomNodeListPrivate *lp, bool start)
extern "C" Q_DECL_EXPORT
QDomNodeList::It *ritual_ZN12QDomNodeList2ItC1EPK19QDomNodeListPrivateb(
    const QDomNodeListPrivate *lp,
    bool start) {
  return new QDomNodeList::It(lp, start);
}

//  bool operator==(const It &lhs, const It &rhs)
extern "C" Q_DECL_EXPORT
bool ritual_ZeqRKN12QDomNodeList2ItES2_(
    const QDomNodeList::It *lhs,
    const QDomNodeList::It *rhs) {
  return operator==(*lhs, *rhs);
}

//  bool operator!=(const It &lhs, const It &rhs)
extern "C" Q_DECL_EXPORT
bool ritual_ZneRKN12QDomNodeList2ItES2_(
    const QDomNodeList::It *lhs,
    const QDomNodeList::It *rhs) {
  return operator!=(*lhs, *rhs);
}

//  QDomNodePrivate *QDomNodeList::It::findNextInOrder(const
//      QDomNodeListPrivate *parent, QDomNodePrivate *current)
extern "C" Q_DECL_EXPORT
QDomNodePrivate *ritual_ZN12QDomNodeList2It15findNextInOrderEPK19QDomNodeListPrivateP15QDomNodePrivate(
    const QDomNodeListPrivate *parent,
    QDomNodePrivate *current) {
  return QDomNodeList::It::findNextInOrder(parent, current);
}

//  QDomNodePrivate *QDomNodeList::It::findPrevInOrder(const
//      QDomNodeListPrivate *parent, QDomNodePrivate *current)
extern "C" Q_DECL_EXPORT
QDomNodePrivate *ritual_ZN12QDomNodeList2It15findPrevInOrderEPK19QDomNodeListPrivateP15QDomNodePrivate(
    const QDomNodeListPrivate *parent,
    QDomNodePrivate *current) {
  return QDomNodeList::It::findPrevInOrder(parent, current);
}

//  QDomNodeList::It::It()
extern "C" Q_DECL_EXPORT
QDomNodeList::It *ritual_ZN12QDomNodeList2ItC1Ev() {
  return new QDomNodeList::It();
}

//  reference QDomNodeList::It::operator*() const
extern "C" Q_DECL_EXPORT
QDomNode *ritual_ZNK12QDomNodeList2ItdeEv(const QDomNodeList::It *self) {
  return new QDomNode(self->operator*());
}

//  pointer QDomNodeList::It::operator->() const
extern "C" Q_DECL_EXPORT
QDomNodeList::It::pointer *ritual_ZNK12QDomNodeList2ItptEv(
    const QDomNodeList::It *self) {
  return new QDomNodeList::It::pointer(self->operator->());
}

//  It &QDomNodeList::It::operator++()
extern "C" Q_DECL_EXPORT
QDomNodeList::It *ritual_ZN12QDomNodeList2ItppEv(QDomNodeList::It *self) {
  return &(self->operator++());
}

//  It QDomNodeList::It::operator++(int a0)
extern "C" Q_DECL_EXPORT
QDomNodeList::It *ritual_ZN12QDomNodeList2ItppEi(
    QDomNodeList::It *self,
    int a0) {
  return new QDomNodeList::It(self->operator++(a0));
}

//  It &QDomNodeList::It::operator--()
extern "C" Q_DECL_EXPORT
QDomNodeList::It *ritual_ZN12QDomNodeList2ItmmEv(QDomNodeList::It *self) {
  return &(self->operator--());
}

//  It QDomNodeList::It::operator--(int a0)
extern "C" Q_DECL_EXPORT
QDomNodeList::It *ritual_ZN12QDomNodeList2ItmmEi(
    QDomNodeList::It *self,
    int a0) {
  return new QDomNodeList::It(self->operator--(a0));
}

//  reads the data member const QDomNodeListPrivate *
//      QDomNodeList::It::parent
extern "C" Q_DECL_EXPORT
const QDomNodeListPrivate *ritual_get_12QDomNodeList2It6parent(
    QDomNodeList::It *self) {
  return self->parent;
}

//  writes the data member const QDomNodeListPrivate *
//      QDomNodeList::It::parent
extern "C" Q_DECL_EXPORT
void ritual_set_12QDomNodeList2It6parent(
    QDomNodeList::It *self,
    const QDomNodeListPrivate *value) {
  self->parent = value;
}

//  reads the data member QDomNodePrivate * QDomNodeList::It::current
extern "C" Q_DECL_EXPORT
QDomNodePrivate *ritual_get_12QDomNodeList2It7current(
    QDomNodeList::It *self) {
  return self->current;
}

//  writes the data member QDomNodePrivate * QDomNodeList::It::current
extern "C" Q_DECL_EXPORT
void ritual_set_12QDomNodeList2It7current(
    QDomNodeList::It *self,
    QDomNodePrivate *value) {
  self->current = value;
}

//  a QDomNodeList::It::pointer a ritual of QDomNodeList::It gave
extern "C" Q_DECL_EXPORT
void ritual_drop_QDomNodeList_It__QDomNodeList_It_pointer(
    QDomNodeList::It::pointer *self) {
  delete self;
}

//  a QDomNodeList::It a ritual of QDomNodeList::It gave
extern "C" Q_DECL_EXPORT
void ritual_drop_QDomNodeList_It__QDomNodeList_It(QDomNodeList::It *self) {
  delete self;
}

#endif  // QT_CONFIG(dom)
#endif  // QT_CONFIG(dom)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#if QT_CONFIG(dom)
#if QT_CONFIG(dom)

//  QDomNodeList::It::~It()
extern "C" Q_DECL_EXPORT
void ritual_ZN12QDomNodeList2ItD1Ev(QDomNodeList::It *self) {
  delete self;
}

#endif  // QT_CONFIG(dom)
#endif  // QT_CONFIG(dom)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

#if QT_CONFIG(dom)
#if QT_CONFIG(dom)

//  the QMetaType of QDomNodeList::It, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QDomNodeList_It() {
  return new QMetaType(QMetaType::fromType<QDomNodeList::It>());
}

#endif  // QT_CONFIG(dom)
#endif  // QT_CONFIG(dom)
