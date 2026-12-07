//  Written by dev_tooling.RitualGenerator from the records of
//  QtCore/qxmlstream.h, Qt 6.12.0. Changes made here are lost.
#include <QtCore/qglobal.h>
#if QT_CONFIG(xmlstream)
#if QT_CONFIG(xmlstream)
#include <QtCore/qxmlstream.h>
#include <QtCore/qanystringview.h>
#include <QtCore/qstring.h>
#include <QtCore/qstringview.h>

//  QXmlStreamAttributes::QXmlStreamAttributes()
extern "C" Q_DECL_EXPORT
QXmlStreamAttributes *ritual_ZN20QXmlStreamAttributesC1Ev() {
  return new QXmlStreamAttributes();
}

//  QStringView QXmlStreamAttributes::value(QAnyStringView namespaceUri,
//      QAnyStringView name) const
extern "C" Q_DECL_EXPORT
QString *ritual_ZNK20QXmlStreamAttributes5valueE14QAnyStringViewS0_(
    const QXmlStreamAttributes *self,
    const QString *namespaceUri,
    const QString *name) {
  return new QString(
      self->value(
          QAnyStringView(*namespaceUri),
          QAnyStringView(*name)).toString());
}

//  QStringView QXmlStreamAttributes::value(QAnyStringView qualifiedName)
//      const
extern "C" Q_DECL_EXPORT
QString *ritual_ZNK20QXmlStreamAttributes5valueE14QAnyStringView(
    const QXmlStreamAttributes *self,
    const QString *qualifiedName) {
  return new QString(self->value(QAnyStringView(*qualifiedName)).toString());
}

//  void QXmlStreamAttributes::append(const QString &namespaceUri, const
//      QString &name, const QString &value)
extern "C" Q_DECL_EXPORT
void ritual_ZN20QXmlStreamAttributes6appendERK7QStringS2_S2_(
    QXmlStreamAttributes *self,
    const QString *namespaceUri,
    const QString *name,
    const QString *value) {
  self->append(*namespaceUri, *name, *value);
}

//  void QXmlStreamAttributes::append(const QString &qualifiedName, const
//      QString &value)
extern "C" Q_DECL_EXPORT
void ritual_ZN20QXmlStreamAttributes6appendERK7QStringS2_(
    QXmlStreamAttributes *self,
    const QString *qualifiedName,
    const QString *value) {
  self->append(*qualifiedName, *value);
}

//  bool QXmlStreamAttributes::hasAttribute(QAnyStringView qualifiedName)
//      const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK20QXmlStreamAttributes12hasAttributeE14QAnyStringView(
    const QXmlStreamAttributes *self,
    const QString *qualifiedName) {
  return self->hasAttribute(QAnyStringView(*qualifiedName));
}

//  bool QXmlStreamAttributes::hasAttribute(QAnyStringView namespaceUri,
//      QAnyStringView name) const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK20QXmlStreamAttributes12hasAttributeE14QAnyStringViewS0_(
    const QXmlStreamAttributes *self,
    const QString *namespaceUri,
    const QString *name) {
  return self->hasAttribute(
      QAnyStringView(*namespaceUri),
      QAnyStringView(*name));
}

//  QXmlStreamAttributes::~QXmlStreamAttributes()
extern "C" Q_DECL_EXPORT
void ritual_ZN20QXmlStreamAttributesD1Ev(QXmlStreamAttributes *self) {
  delete self;
}

#endif  // QT_CONFIG(xmlstream)
#endif  // QT_CONFIG(xmlstream)

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#if QT_CONFIG(xmlstream)
#if QT_CONFIG(xmlstream)

//  QXmlStreamAttributes::QXmlStreamAttributes(const QXmlStreamAttributes
//      &other)
extern "C" Q_DECL_EXPORT
QXmlStreamAttributes *ritual_ZN20QXmlStreamAttributesC1ERKS_(
    const QXmlStreamAttributes *other) {
  return new QXmlStreamAttributes(*other);
}

#endif  // QT_CONFIG(xmlstream)
#endif  // QT_CONFIG(xmlstream)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

#if QT_CONFIG(xmlstream)
#if QT_CONFIG(xmlstream)

//  the QMetaType of QXmlStreamAttributes, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QXmlStreamAttributes() {
  return new QMetaType(QMetaType::fromType<QXmlStreamAttributes>());
}

#endif  // QT_CONFIG(xmlstream)
#endif  // QT_CONFIG(xmlstream)
