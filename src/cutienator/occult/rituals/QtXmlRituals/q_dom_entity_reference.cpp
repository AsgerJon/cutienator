//  Written by dev_tooling.RitualGenerator from the records of QtXml/qdom.h,
//  Qt 6.12.0. Changes made here are lost.
#include <QtXml/qtxmlglobal.h>
#if QT_CONFIG(dom)
#if QT_CONFIG(dom)
#include <QtXml/qdom.h>

//  QDomEntityReference::QDomEntityReference()
extern "C" Q_DECL_EXPORT
QDomEntityReference *ritual_ZN19QDomEntityReferenceC1Ev() {
  return new QDomEntityReference();
}

//  QDomEntityReference::QDomEntityReference(const QDomEntityReference
//      &entityReference)
extern "C" Q_DECL_EXPORT
QDomEntityReference *ritual_ZN19QDomEntityReferenceC1ERKS_(
    const QDomEntityReference *entityReference) {
  return new QDomEntityReference(*entityReference);
}

//  QDomEntityReference &QDomEntityReference::operator=(const
//      QDomEntityReference &other)
extern "C" Q_DECL_EXPORT
QDomEntityReference *ritual_ZN19QDomEntityReferenceaSERKS_(
    QDomEntityReference *self,
    const QDomEntityReference *other) {
  return &(self->operator=(*other));
}

//  QDomNode::NodeType QDomEntityReference::nodeType() const
extern "C" Q_DECL_EXPORT
QDomNode::NodeType ritual_ZNK19QDomEntityReference8nodeTypeEv(
    const QDomEntityReference *self) {
  return self->nodeType();
}

//  QDomEntityReference::QDomEntityReference(QDomEntityReferencePrivate *a0)
extern "C" Q_DECL_EXPORT
QDomEntityReference *ritual_ZN19QDomEntityReferenceC1EP26QDomEntityReferencePrivate(
    QDomEntityReferencePrivate *a0) {
  return new QDomEntityReference(a0);
}

//  QDomEntityReference::~QDomEntityReference()
extern "C" Q_DECL_EXPORT
void ritual_ZN19QDomEntityReferenceD1Ev(QDomEntityReference *self) {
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

//  the QMetaType of QDomEntityReference, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QDomEntityReference() {
  return new QMetaType(QMetaType::fromType<QDomEntityReference>());
}

#endif  // QT_CONFIG(dom)
#endif  // QT_CONFIG(dom)
