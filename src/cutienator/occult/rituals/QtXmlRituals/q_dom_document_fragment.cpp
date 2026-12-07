//  Written by dev_tooling.RitualGenerator from the records of QtXml/qdom.h,
//  Qt 6.12.0. Changes made here are lost.
#include <QtXml/qtxmlglobal.h>
#if QT_CONFIG(dom)
#if QT_CONFIG(dom)
#include <QtXml/qdom.h>

//  QDomDocumentFragment::QDomDocumentFragment()
extern "C" Q_DECL_EXPORT
QDomDocumentFragment *ritual_ZN20QDomDocumentFragmentC1Ev() {
  return new QDomDocumentFragment();
}

//  QDomDocumentFragment::QDomDocumentFragment(const QDomDocumentFragment
//      &documentFragment)
extern "C" Q_DECL_EXPORT
QDomDocumentFragment *ritual_ZN20QDomDocumentFragmentC1ERKS_(
    const QDomDocumentFragment *documentFragment) {
  return new QDomDocumentFragment(*documentFragment);
}

//  QDomDocumentFragment &QDomDocumentFragment::operator=(const
//      QDomDocumentFragment &other)
extern "C" Q_DECL_EXPORT
QDomDocumentFragment *ritual_ZN20QDomDocumentFragmentaSERKS_(
    QDomDocumentFragment *self,
    const QDomDocumentFragment *other) {
  return &(self->operator=(*other));
}

//  QDomNode::NodeType QDomDocumentFragment::nodeType() const
extern "C" Q_DECL_EXPORT
QDomNode::NodeType ritual_ZNK20QDomDocumentFragment8nodeTypeEv(
    const QDomDocumentFragment *self) {
  return self->nodeType();
}

//  QDomDocumentFragment::QDomDocumentFragment(QDomDocumentFragmentPrivate
//      *a0)
extern "C" Q_DECL_EXPORT
QDomDocumentFragment *ritual_ZN20QDomDocumentFragmentC1EP27QDomDocumentFragmentPrivate(
    QDomDocumentFragmentPrivate *a0) {
  return new QDomDocumentFragment(a0);
}

//  QDomDocumentFragment::~QDomDocumentFragment()
extern "C" Q_DECL_EXPORT
void ritual_ZN20QDomDocumentFragmentD1Ev(QDomDocumentFragment *self) {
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

//  the QMetaType of QDomDocumentFragment, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QDomDocumentFragment() {
  return new QMetaType(QMetaType::fromType<QDomDocumentFragment>());
}

#endif  // QT_CONFIG(dom)
#endif  // QT_CONFIG(dom)
