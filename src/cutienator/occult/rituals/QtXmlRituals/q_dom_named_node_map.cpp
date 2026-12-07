//  Written by dev_tooling.RitualGenerator from the records of QtXml/qdom.h,
//  Qt 6.12.0. Changes made here are lost.
#include <QtXml/qtxmlglobal.h>
#if QT_CONFIG(dom)
#if QT_CONFIG(dom)
#include <QtXml/qdom.h>
#include <QtCore/qstring.h>

//  QDomNamedNodeMap::QDomNamedNodeMap()
extern "C" Q_DECL_EXPORT
QDomNamedNodeMap *ritual_ZN16QDomNamedNodeMapC1Ev() {
  return new QDomNamedNodeMap();
}

//  QDomNamedNodeMap::QDomNamedNodeMap(const QDomNamedNodeMap &namedNodeMap)
extern "C" Q_DECL_EXPORT
QDomNamedNodeMap *ritual_ZN16QDomNamedNodeMapC1ERKS_(
    const QDomNamedNodeMap *namedNodeMap) {
  return new QDomNamedNodeMap(*namedNodeMap);
}

//  QDomNamedNodeMap &QDomNamedNodeMap::operator=(const QDomNamedNodeMap
//      &other)
extern "C" Q_DECL_EXPORT
QDomNamedNodeMap *ritual_ZN16QDomNamedNodeMapaSERKS_(
    QDomNamedNodeMap *self,
    const QDomNamedNodeMap *other) {
  return &(self->operator=(*other));
}

//  bool QDomNamedNodeMap::operator==(const QDomNamedNodeMap &other) const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK16QDomNamedNodeMapeqERKS_(
    const QDomNamedNodeMap *self,
    const QDomNamedNodeMap *other) {
  return self->operator==(*other);
}

//  bool QDomNamedNodeMap::operator!=(const QDomNamedNodeMap &other) const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK16QDomNamedNodeMapneERKS_(
    const QDomNamedNodeMap *self,
    const QDomNamedNodeMap *other) {
  return self->operator!=(*other);
}

//  QDomNamedNodeMap::~QDomNamedNodeMap()
extern "C" Q_DECL_EXPORT
void ritual_ZN16QDomNamedNodeMapD1Ev(QDomNamedNodeMap *self) {
  delete self;
}

//  QDomNode QDomNamedNodeMap::namedItem(const QString &name) const
extern "C" Q_DECL_EXPORT
QDomNode *ritual_ZNK16QDomNamedNodeMap9namedItemERK7QString(
    const QDomNamedNodeMap *self,
    const QString *name) {
  return new QDomNode(self->namedItem(*name));
}

//  QDomNode QDomNamedNodeMap::setNamedItem(const QDomNode &newNode)
extern "C" Q_DECL_EXPORT
QDomNode *ritual_ZN16QDomNamedNodeMap12setNamedItemERK8QDomNode(
    QDomNamedNodeMap *self,
    const QDomNode *newNode) {
  return new QDomNode(self->setNamedItem(*newNode));
}

//  QDomNode QDomNamedNodeMap::removeNamedItem(const QString &name)
extern "C" Q_DECL_EXPORT
QDomNode *ritual_ZN16QDomNamedNodeMap15removeNamedItemERK7QString(
    QDomNamedNodeMap *self,
    const QString *name) {
  return new QDomNode(self->removeNamedItem(*name));
}

//  QDomNode QDomNamedNodeMap::item(int index) const
extern "C" Q_DECL_EXPORT
QDomNode *ritual_ZNK16QDomNamedNodeMap4itemEi(
    const QDomNamedNodeMap *self,
    int index) {
  return new QDomNode(self->item(index));
}

//  QDomNode QDomNamedNodeMap::namedItemNS(const QString &nsURI, const
//      QString &localName) const
extern "C" Q_DECL_EXPORT
QDomNode *ritual_ZNK16QDomNamedNodeMap11namedItemNSERK7QStringS2_(
    const QDomNamedNodeMap *self,
    const QString *nsURI,
    const QString *localName) {
  return new QDomNode(self->namedItemNS(*nsURI, *localName));
}

//  QDomNode QDomNamedNodeMap::setNamedItemNS(const QDomNode &newNode)
extern "C" Q_DECL_EXPORT
QDomNode *ritual_ZN16QDomNamedNodeMap14setNamedItemNSERK8QDomNode(
    QDomNamedNodeMap *self,
    const QDomNode *newNode) {
  return new QDomNode(self->setNamedItemNS(*newNode));
}

//  QDomNode QDomNamedNodeMap::removeNamedItemNS(const QString &nsURI, const
//      QString &localName)
extern "C" Q_DECL_EXPORT
QDomNode *ritual_ZN16QDomNamedNodeMap17removeNamedItemNSERK7QStringS2_(
    QDomNamedNodeMap *self,
    const QString *nsURI,
    const QString *localName) {
  return new QDomNode(self->removeNamedItemNS(*nsURI, *localName));
}

//  int QDomNamedNodeMap::length() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK16QDomNamedNodeMap6lengthEv(const QDomNamedNodeMap *self) {
  return self->length();
}

//  int QDomNamedNodeMap::count() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK16QDomNamedNodeMap5countEv(const QDomNamedNodeMap *self) {
  return self->count();
}

//  int QDomNamedNodeMap::size() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK16QDomNamedNodeMap4sizeEv(const QDomNamedNodeMap *self) {
  return self->size();
}

//  bool QDomNamedNodeMap::isEmpty() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK16QDomNamedNodeMap7isEmptyEv(const QDomNamedNodeMap *self) {
  return self->isEmpty();
}

//  bool QDomNamedNodeMap::contains(const QString &name) const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK16QDomNamedNodeMap8containsERK7QString(
    const QDomNamedNodeMap *self,
    const QString *name) {
  return self->contains(*name);
}

//  QDomNamedNodeMap::QDomNamedNodeMap(QDomNamedNodeMapPrivate *a0)
extern "C" Q_DECL_EXPORT
QDomNamedNodeMap *ritual_ZN16QDomNamedNodeMapC1EP23QDomNamedNodeMapPrivate(
    QDomNamedNodeMapPrivate *a0) {
  return new QDomNamedNodeMap(a0);
}

#endif  // QT_CONFIG(dom)
#endif  // QT_CONFIG(dom)

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#if QT_CONFIG(dom)
#if QT_CONFIG(dom)

//  reads the data member QDomNamedNodeMapPrivate * QDomNamedNodeMap::impl
extern "C" Q_DECL_EXPORT
QDomNamedNodeMapPrivate *ritual_get_16QDomNamedNodeMap4impl(
    QDomNamedNodeMap *self) {
  return self->impl;
}

//  writes the data member QDomNamedNodeMapPrivate * QDomNamedNodeMap::impl
extern "C" Q_DECL_EXPORT
void ritual_set_16QDomNamedNodeMap4impl(
    QDomNamedNodeMap *self,
    QDomNamedNodeMapPrivate *value) {
  self->impl = value;
}

#endif  // QT_CONFIG(dom)
#endif  // QT_CONFIG(dom)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

#if QT_CONFIG(dom)
#if QT_CONFIG(dom)

//  the QMetaType of QDomNamedNodeMap, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QDomNamedNodeMap() {
  return new QMetaType(QMetaType::fromType<QDomNamedNodeMap>());
}

#endif  // QT_CONFIG(dom)
#endif  // QT_CONFIG(dom)
