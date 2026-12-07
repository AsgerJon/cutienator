//  Written by dev_tooling.RitualGenerator from the records of QtXml/qdom.h,
//  Qt 6.12.0. Changes made here are lost.
#include <QtXml/qtxmlglobal.h>
#if QT_CONFIG(dom)
#if QT_CONFIG(dom)
#include <QtXml/qdom.h>
#include <QtCore/qstring.h>

//  QDomNotation::QDomNotation()
extern "C" Q_DECL_EXPORT
QDomNotation *ritual_ZN12QDomNotationC1Ev() {
  return new QDomNotation();
}

//  QDomNotation::QDomNotation(const QDomNotation &notation)
extern "C" Q_DECL_EXPORT
QDomNotation *ritual_ZN12QDomNotationC1ERKS_(const QDomNotation *notation) {
  return new QDomNotation(*notation);
}

//  QDomNotation &QDomNotation::operator=(const QDomNotation &other)
extern "C" Q_DECL_EXPORT
QDomNotation *ritual_ZN12QDomNotationaSERKS_(
    QDomNotation *self,
    const QDomNotation *other) {
  return &(self->operator=(*other));
}

//  QString QDomNotation::publicId() const
extern "C" Q_DECL_EXPORT
QString *ritual_ZNK12QDomNotation8publicIdEv(const QDomNotation *self) {
  return new QString(self->publicId());
}

//  QString QDomNotation::systemId() const
extern "C" Q_DECL_EXPORT
QString *ritual_ZNK12QDomNotation8systemIdEv(const QDomNotation *self) {
  return new QString(self->systemId());
}

//  QDomNode::NodeType QDomNotation::nodeType() const
extern "C" Q_DECL_EXPORT
QDomNode::NodeType ritual_ZNK12QDomNotation8nodeTypeEv(
    const QDomNotation *self) {
  return self->nodeType();
}

//  QDomNotation::QDomNotation(QDomNotationPrivate *a0)
extern "C" Q_DECL_EXPORT
QDomNotation *ritual_ZN12QDomNotationC1EP19QDomNotationPrivate(
    QDomNotationPrivate *a0) {
  return new QDomNotation(a0);
}

//  QDomNotation::~QDomNotation()
extern "C" Q_DECL_EXPORT
void ritual_ZN12QDomNotationD1Ev(QDomNotation *self) {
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

//  the QMetaType of QDomNotation, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QDomNotation() {
  return new QMetaType(QMetaType::fromType<QDomNotation>());
}

#endif  // QT_CONFIG(dom)
#endif  // QT_CONFIG(dom)
