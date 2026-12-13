//  Written by dev_tooling.RitualGenerator from the records of QtXml/qdom.h,
//  Qt 6.12.0. Edited by hand on 2026-12-13 (the ledger's P3), after the
//  ritual removing a const_reverse_iterator:
//  ritual_cute_dom_node_list_iterator_at, _equal, _step and _plus, for
//  QDomNodeList.const_iterator. Kept as it is when the generator runs
//  again.
#include <iterator>
#include <QtXml/qtxmlglobal.h>
#if QT_CONFIG(dom)
#if QT_CONFIG(dom)
#include <QtXml/qdom.h>
#include <QtXml/QDomNodeList>

//  QDomNodeList::QDomNodeList()
extern "C" Q_DECL_EXPORT
QDomNodeList *ritual_ZN12QDomNodeListC1Ev() {
  return new QDomNodeList();
}

//  QDomNodeList::QDomNodeList(const QDomNodeList &nodeList)
extern "C" Q_DECL_EXPORT
QDomNodeList *ritual_ZN12QDomNodeListC1ERKS_(const QDomNodeList *nodeList) {
  return new QDomNodeList(*nodeList);
}

//  QDomNodeList &QDomNodeList::operator=(const QDomNodeList &other)
extern "C" Q_DECL_EXPORT
QDomNodeList *ritual_ZN12QDomNodeListaSERKS_(
    QDomNodeList *self,
    const QDomNodeList *other) {
  return &(self->operator=(*other));
}

//  QDomNodeList::~QDomNodeList()
extern "C" Q_DECL_EXPORT
void ritual_ZN12QDomNodeListD1Ev(QDomNodeList *self) {
  delete self;
}

//  QDomNode QDomNodeList::item(int index) const
extern "C" Q_DECL_EXPORT
QDomNode *ritual_ZNK12QDomNodeList4itemEi(
    const QDomNodeList *self,
    int index) {
  return new QDomNode(self->item(index));
}

//  QDomNode QDomNodeList::at(int index) const
extern "C" Q_DECL_EXPORT
QDomNode *ritual_ZNK12QDomNodeList2atEi(
    const QDomNodeList *self,
    int index) {
  return new QDomNode(self->at(index));
}

//  int QDomNodeList::length() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK12QDomNodeList6lengthEv(const QDomNodeList *self) {
  return self->length();
}

//  int QDomNodeList::count() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK12QDomNodeList5countEv(const QDomNodeList *self) {
  return self->count();
}

//  int QDomNodeList::size() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK12QDomNodeList4sizeEv(const QDomNodeList *self) {
  return self->size();
}

//  bool QDomNodeList::isEmpty() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK12QDomNodeList7isEmptyEv(const QDomNodeList *self) {
  return self->isEmpty();
}

//  bool operator==(const QDomNodeList &lhs, const QDomNodeList &rhs)
extern "C" Q_DECL_EXPORT
bool ritual_ZeqRK12QDomNodeListS1_(
    const QDomNodeList *lhs,
    const QDomNodeList *rhs) {
  return operator==(*lhs, *rhs);
}

//  bool operator!=(const QDomNodeList &lhs, const QDomNodeList &rhs)
extern "C" Q_DECL_EXPORT
bool ritual_ZneRK12QDomNodeListS1_(
    const QDomNodeList *lhs,
    const QDomNodeList *rhs) {
  return operator!=(*lhs, *rhs);
}


//  const_iterator QDomNodeList::begin() const
extern "C" Q_DECL_EXPORT
QDomNodeList::const_iterator *ritual_ZNK12QDomNodeList5beginEv(
    const QDomNodeList *self) {
  return new QDomNodeList::const_iterator(self->begin());
}

//  const_iterator QDomNodeList::end() const
extern "C" Q_DECL_EXPORT
QDomNodeList::const_iterator *ritual_ZNK12QDomNodeList3endEv(
    const QDomNodeList *self) {
  return new QDomNodeList::const_iterator(self->end());
}

//  const_iterator QDomNodeList::cbegin() const
extern "C" Q_DECL_EXPORT
QDomNodeList::const_iterator *ritual_ZNK12QDomNodeList6cbeginEv(
    const QDomNodeList *self) {
  return new QDomNodeList::const_iterator(self->cbegin());
}

//  const_iterator QDomNodeList::cend() const
extern "C" Q_DECL_EXPORT
QDomNodeList::const_iterator *ritual_ZNK12QDomNodeList4cendEv(
    const QDomNodeList *self) {
  return new QDomNodeList::const_iterator(self->cend());
}

//  const_reverse_iterator QDomNodeList::rbegin() const
extern "C" Q_DECL_EXPORT
QDomNodeList::const_reverse_iterator *ritual_ZNK12QDomNodeList6rbeginEv(
    const QDomNodeList *self) {
  return new QDomNodeList::const_reverse_iterator(self->rbegin());
}

//  const_reverse_iterator QDomNodeList::rend() const
extern "C" Q_DECL_EXPORT
QDomNodeList::const_reverse_iterator *ritual_ZNK12QDomNodeList4rendEv(
    const QDomNodeList *self) {
  return new QDomNodeList::const_reverse_iterator(self->rend());
}

//  const_reverse_iterator QDomNodeList::crbegin() const
extern "C" Q_DECL_EXPORT
QDomNodeList::const_reverse_iterator *ritual_ZNK12QDomNodeList7crbeginEv(
    const QDomNodeList *self) {
  return new QDomNodeList::const_reverse_iterator(self->crbegin());
}

//  const_reverse_iterator QDomNodeList::crend() const
extern "C" Q_DECL_EXPORT
QDomNodeList::const_reverse_iterator *ritual_ZNK12QDomNodeList5crendEv(
    const QDomNodeList *self) {
  return new QDomNodeList::const_reverse_iterator(self->crend());
}

//  const_iterator QDomNodeList::constBegin() const
extern "C" Q_DECL_EXPORT
QDomNodeList::const_iterator *ritual_ZNK12QDomNodeList10constBeginEv(
    const QDomNodeList *self) {
  return new QDomNodeList::const_iterator(self->constBegin());
}

//  const_iterator QDomNodeList::constEnd() const
extern "C" Q_DECL_EXPORT
QDomNodeList::const_iterator *ritual_ZNK12QDomNodeList8constEndEv(
    const QDomNodeList *self) {
  return new QDomNodeList::const_iterator(self->constEnd());
}


//  a QDomNodeList::const_iterator a ritual of QDomNodeList gave
extern "C" Q_DECL_EXPORT
void ritual_drop_QDomNodeList__QDomNodeList_const_iterator(
    QDomNodeList::const_iterator *self) {
  delete self;
}

//  a QDomNodeList::const_reverse_iterator a ritual of QDomNodeList gave
extern "C" Q_DECL_EXPORT
void ritual_drop_QDomNodeList__QDomNodeList_const_reverse_iterator(
    QDomNodeList::const_reverse_iterator *self) {
  delete self;
}

//  Added by hand on 2026-12-13 (the ledger's P3), for the cute class
//  QDomNodeList.const_iterator, Python's side of Qt's
//  'QDomNodeList::const_iterator', which begin, end, cbegin, cend,
//  constBegin and constEnd give: the class Qt writes as 'It' in a private
//  part of QDomNodeList and names in its public part 'using
//  const_iterator = It;'. It stands at a node of the list and steps one
//  node at a time, on or back: Qt writes 'operator*', 'operator++',
//  'operator--' and 'operator==' on it, and no 'operator[]', 'operator+'
//  or 'operator+='. Each ritual is one of those operators, or the function
//  of the C++ standard library that runs them a number of times, on one
//  the rituals of begin and the like made with 'new', which
//  'ritual_drop_QDomNodeList__QDomNodeList_const_iterator' removes; each
//  names the class by its public name only.

//  reference const_iterator::operator*() const, on 'std::next(it, n)':
//  the node 'n' steps on from where the iterator stands, back with 'n'
//  below 0; with 0, C++'s '*it'. A copy for Python, which
//  'ritual_ZN8QDomNodeD1Ev' removes.
extern "C" Q_DECL_EXPORT
QDomNode *ritual_cute_dom_node_list_iterator_at(
    const QDomNodeList::const_iterator *self,
    qsizetype n) {
  return new QDomNode(*std::next(*self, n));
}

//  bool operator==(const const_iterator &lhs, const const_iterator &rhs)
extern "C" Q_DECL_EXPORT
bool ritual_cute_dom_node_list_iterator_equal(
    const QDomNodeList::const_iterator *x,
    const QDomNodeList::const_iterator *y) {
  return *x == *y;
}

//  const_iterator &const_iterator::operator++() and operator--(), by
//  'std::advance(it, n)': 'n' steps on, back with 'n' below 0; '++' is
//  1, '--' is -1.
extern "C" Q_DECL_EXPORT
void ritual_cute_dom_node_list_iterator_step(
    QDomNodeList::const_iterator *self,
    qsizetype n) {
  std::advance(*self, n);
}

//  'std::next(it, n)': a new iterator 'n' steps on, back with 'n' below
//  0; with 0, a copy of the iterator. It is one
//  'ritual_drop_QDomNodeList__QDomNodeList_const_iterator' removes.
extern "C" Q_DECL_EXPORT
QDomNodeList::const_iterator *ritual_cute_dom_node_list_iterator_plus(
    const QDomNodeList::const_iterator *self,
    qsizetype n) {
  return new QDomNodeList::const_iterator(std::next(*self, n));
}

#endif  // QT_CONFIG(dom)
#endif  // QT_CONFIG(dom)

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#if QT_CONFIG(dom)
#if QT_CONFIG(dom)



#endif  // QT_CONFIG(dom)
#endif  // QT_CONFIG(dom)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

#if QT_CONFIG(dom)
#if QT_CONFIG(dom)

//  the QMetaType of QDomNodeList, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QDomNodeList() {
  return new QMetaType(QMetaType::fromType<QDomNodeList>());
}

#endif  // QT_CONFIG(dom)
#endif  // QT_CONFIG(dom)
