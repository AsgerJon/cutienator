//  Written by dev_tooling.RitualGenerator from the records of QtXml/qdom.h,
//  Qt 6.12.0. Edited by hand on 2026-12-23 (the ledger's P247):
//  'ownerElement'. Kept as it is when the generator runs again.
#include <QtXml/qtxmlglobal.h>
#if QT_CONFIG(dom)
#if QT_CONFIG(dom)
#include <QtXml/qdom.h>
#include <QtCore/qstring.h>

//  QDomAttr::QDomAttr()
extern "C" Q_DECL_EXPORT
QDomAttr *ritual_ZN8QDomAttrC1Ev() {
  return new QDomAttr();
}

//  QDomAttr::QDomAttr(const QDomAttr &attr)
extern "C" Q_DECL_EXPORT
QDomAttr *ritual_ZN8QDomAttrC1ERKS_(const QDomAttr *attr) {
  return new QDomAttr(*attr);
}

//  QDomAttr &QDomAttr::operator=(const QDomAttr &other)
extern "C" Q_DECL_EXPORT
QDomAttr *ritual_ZN8QDomAttraSERKS_(QDomAttr *self, const QDomAttr *other) {
  return &(self->operator=(*other));
}

//  QString QDomAttr::name() const
extern "C" Q_DECL_EXPORT
QString *ritual_ZNK8QDomAttr4nameEv(const QDomAttr *self) {
  return new QString(self->name());
}

//  bool QDomAttr::specified() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK8QDomAttr9specifiedEv(const QDomAttr *self) {
  return self->specified();
}

//  QDomElement QDomAttr::ownerElement() const
extern "C" Q_DECL_EXPORT
QDomElement *ritual_ZNK8QDomAttr12ownerElementEv(const QDomAttr *self) {
  //  By hand on 2026-12-23 (the ledger's P247): one of no element, as
  //  'createAttribute' gives. Qt reads through its parent without a look.
  if (self->parentNode().isNull()) return new QDomElement();
  return new QDomElement(self->ownerElement());
}

//  QString QDomAttr::value() const
extern "C" Q_DECL_EXPORT
QString *ritual_ZNK8QDomAttr5valueEv(const QDomAttr *self) {
  return new QString(self->value());
}

//  void QDomAttr::setValue(const QString &value)
extern "C" Q_DECL_EXPORT
void ritual_ZN8QDomAttr8setValueERK7QString(
    QDomAttr *self,
    const QString *value) {
  self->setValue(*value);
}

//  QDomNode::NodeType QDomAttr::nodeType() const
extern "C" Q_DECL_EXPORT
QDomNode::NodeType ritual_ZNK8QDomAttr8nodeTypeEv(const QDomAttr *self) {
  return self->nodeType();
}


//  QDomAttr::~QDomAttr()
extern "C" Q_DECL_EXPORT
void ritual_ZN8QDomAttrD1Ev(QDomAttr *self) {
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

//  the QMetaType of QDomAttr, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QDomAttr() {
  return new QMetaType(QMetaType::fromType<QDomAttr>());
}

#endif  // QT_CONFIG(dom)
#endif  // QT_CONFIG(dom)
