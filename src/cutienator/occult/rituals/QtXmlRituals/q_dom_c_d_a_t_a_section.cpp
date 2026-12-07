//  Written by dev_tooling.RitualGenerator from the records of QtXml/qdom.h,
//  Qt 6.12.0. Changes made here are lost.
#include <QtXml/qtxmlglobal.h>
#if QT_CONFIG(dom)
#if QT_CONFIG(dom)
#include <QtXml/qdom.h>

//  QDomCDATASection::QDomCDATASection()
extern "C" Q_DECL_EXPORT
QDomCDATASection *ritual_ZN16QDomCDATASectionC1Ev() {
  return new QDomCDATASection();
}

//  QDomCDATASection::QDomCDATASection(const QDomCDATASection &cdataSection)
extern "C" Q_DECL_EXPORT
QDomCDATASection *ritual_ZN16QDomCDATASectionC1ERKS_(
    const QDomCDATASection *cdataSection) {
  return new QDomCDATASection(*cdataSection);
}

//  QDomCDATASection &QDomCDATASection::operator=(const QDomCDATASection
//      &other)
extern "C" Q_DECL_EXPORT
QDomCDATASection *ritual_ZN16QDomCDATASectionaSERKS_(
    QDomCDATASection *self,
    const QDomCDATASection *other) {
  return &(self->operator=(*other));
}

//  QDomNode::NodeType QDomCDATASection::nodeType() const
extern "C" Q_DECL_EXPORT
QDomNode::NodeType ritual_ZNK16QDomCDATASection8nodeTypeEv(
    const QDomCDATASection *self) {
  return self->nodeType();
}

//  QDomCDATASection::QDomCDATASection(QDomCDATASectionPrivate *a0)
extern "C" Q_DECL_EXPORT
QDomCDATASection *ritual_ZN16QDomCDATASectionC1EP23QDomCDATASectionPrivate(
    QDomCDATASectionPrivate *a0) {
  return new QDomCDATASection(a0);
}

//  QDomCDATASection::~QDomCDATASection()
extern "C" Q_DECL_EXPORT
void ritual_ZN16QDomCDATASectionD1Ev(QDomCDATASection *self) {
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

//  the QMetaType of QDomCDATASection, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QDomCDATASection() {
  return new QMetaType(QMetaType::fromType<QDomCDATASection>());
}

#endif  // QT_CONFIG(dom)
#endif  // QT_CONFIG(dom)
