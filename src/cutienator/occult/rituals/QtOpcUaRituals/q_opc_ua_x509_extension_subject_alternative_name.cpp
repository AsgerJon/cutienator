//  Written by dev_tooling.RitualGenerator from the records of
//  QtOpcUa/qopcuax509extensionsubjectalternativename.h, Qt 6.12.0.
//  Edited by hand on 2026-11-25: the include of
//  <QtOpcUa/qtopcua-config.h> before the #if, as it defines
//  QT_CONFIG(gds); the long #if line split in two.
//  Kept as it is when the generator runs again.
//  Edited by hand on 2026-12-06: ritual_cute_opc_ua_san_entry_count,
//  ritual_cute_opc_ua_san_entry_type and ritual_cute_opc_ua_san_entry_value
//  added, written by hand and kept by hand; see bin/dev_tooling/by_hand.txt.
#include <QtCore/private/qglobal_p.h>
#include <QtOpcUa/qopcuaglobal.h>
#include <QtOpcUa/qtopcua-config.h>
#if QT_CONFIG(gds) && QT_CONFIG(openssl) \
    && !defined(Q_OS_DARWIN) && !defined(Q_OS_WINRT)
#include <QtOpcUa/QtOpcUa>
#include <QtOpcUa/qopcuax509extensionsubjectalternativename.h>
#include <QtCore/qstring.h>

//  QOpcUaX509ExtensionSubjectAlternativeName::QOpcUaX509ExtensionSubjectAlte
//      rnativeName()
extern "C" Q_DECL_EXPORT
QOpcUaX509ExtensionSubjectAlternativeName *ritual_ZN41QOpcUaX509ExtensionSubjectAlternativeNameC1Ev() {
  return new QOpcUaX509ExtensionSubjectAlternativeName();
}

//  QOpcUaX509ExtensionSubjectAlternativeName::QOpcUaX509ExtensionSubjectAlte
//      rnativeName(const QOpcUaX509ExtensionSubjectAlternativeName &a0)
extern "C" Q_DECL_EXPORT
QOpcUaX509ExtensionSubjectAlternativeName *ritual_ZN41QOpcUaX509ExtensionSubjectAlternativeNameC1ERKS_(
    const QOpcUaX509ExtensionSubjectAlternativeName *a0) {
  return new QOpcUaX509ExtensionSubjectAlternativeName(*a0);
}

//  QOpcUaX509ExtensionSubjectAlternativeName
//      &QOpcUaX509ExtensionSubjectAlternativeName::operator=(const
//      QOpcUaX509ExtensionSubjectAlternativeName &a0)
extern "C" Q_DECL_EXPORT
QOpcUaX509ExtensionSubjectAlternativeName *ritual_ZN41QOpcUaX509ExtensionSubjectAlternativeNameaSERKS_(
    QOpcUaX509ExtensionSubjectAlternativeName *self,
    const QOpcUaX509ExtensionSubjectAlternativeName *a0) {
  return &(self->operator=(*a0));
}

//  bool QOpcUaX509ExtensionSubjectAlternativeName::operator==(const
//      QOpcUaX509ExtensionSubjectAlternativeName &rhs) const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK41QOpcUaX509ExtensionSubjectAlternativeNameeqERKS_(
    const QOpcUaX509ExtensionSubjectAlternativeName *self,
    const QOpcUaX509ExtensionSubjectAlternativeName *rhs) {
  return self->operator==(*rhs);
}

//  QOpcUaX509ExtensionSubjectAlternativeName::~QOpcUaX509ExtensionSubjectAlt
//      ernativeName()
extern "C" Q_DECL_EXPORT
void ritual_ZN41QOpcUaX509ExtensionSubjectAlternativeNameD1Ev(
    QOpcUaX509ExtensionSubjectAlternativeName *self) {
  delete self;
}

//  void QOpcUaX509ExtensionSubjectAlternativeName::addEntry(Type type, const
//      QString &value)
extern "C" Q_DECL_EXPORT
void ritual_ZN41QOpcUaX509ExtensionSubjectAlternativeName8addEntryENS_4TypeERK7QString(
    QOpcUaX509ExtensionSubjectAlternativeName *self,
    QOpcUaX509ExtensionSubjectAlternativeName::Type type,
    const QString *value) {
  self->addEntry(type, *value);
}

//  const QList<std::pair<Type, QString>>
//      &QOpcUaX509ExtensionSubjectAlternativeName::entries() const
extern "C" Q_DECL_EXPORT
const QList<std::pair<QOpcUaX509ExtensionSubjectAlternativeName::Type, QString>> *ritual_ZNK41QOpcUaX509ExtensionSubjectAlternativeName7entriesEv(
    const QOpcUaX509ExtensionSubjectAlternativeName *self) {
  return &(self->entries());
}

//  Written by hand on 2026-12-06, for
//  QOpcUaX509ExtensionSubjectAlternativeName.entries: the number of the
//  entries of the list the ritual of 'entries' gave, Qt's own, as a list
//  of std::pair has no cute class. Python reads each entry by the two
//  rituals below, into a tuple.
extern "C" Q_DECL_EXPORT
qsizetype ritual_cute_opc_ua_san_entry_count(
    const QList<std::pair<QOpcUaX509ExtensionSubjectAlternativeName::Type,
                          QString>> *entries) {
  return entries->size();
}

//  Written by hand on 2026-12-06, for
//  QOpcUaX509ExtensionSubjectAlternativeName.entries: the type of the
//  entry at 'index', by its number. Python asks only for an index below
//  the count.
extern "C" Q_DECL_EXPORT
int ritual_cute_opc_ua_san_entry_type(
    const QList<std::pair<QOpcUaX509ExtensionSubjectAlternativeName::Type,
                          QString>> *entries,
    qsizetype index) {
  return static_cast<int>(entries->at(index).first);
}

//  Written by hand on 2026-12-06, for
//  QOpcUaX509ExtensionSubjectAlternativeName.entries: the text of the
//  entry at 'index'.
extern "C" Q_DECL_EXPORT
QString *ritual_cute_opc_ua_san_entry_value(
    const QList<std::pair<QOpcUaX509ExtensionSubjectAlternativeName::Type,
                          QString>> *entries,
    qsizetype index) {
  return new QString(entries->at(index).second);
}

#endif  // QT_CONFIG(gds) && QT_CONFIG(openssl) && !defined(Q_OS_DARWIN) && !defined(Q_OS_WINRT)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

#if QT_CONFIG(gds) && QT_CONFIG(openssl) && !defined(Q_OS_DARWIN) && !defined(Q_OS_WINRT)

//  the QMetaType of QOpcUaX509ExtensionSubjectAlternativeName, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QOpcUaX509ExtensionSubjectAlternativeName() {
  return new QMetaType(QMetaType::fromType<QOpcUaX509ExtensionSubjectAlternativeName>());
}

#endif  // QT_CONFIG(gds) && QT_CONFIG(openssl) && !defined(Q_OS_DARWIN) && !defined(Q_OS_WINRT)
