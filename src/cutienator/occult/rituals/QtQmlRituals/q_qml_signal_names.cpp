//  Written by dev_tooling.RitualGenerator from the records of
//  QtQml/6.12.0/QtQml/private/qqmlsignalnames_p.h, Qt 6.12.0. Changes made
//  here are lost.
//  Edited by hand on 2026-12-05: the ritual of
//  changedHandlerNameToPropertyName(QUtf8StringView) no longer calls
//  Qt's function. Qt 6.12.0 declares that overload in
//  qqmlsignalnames_p.h but qqmlsignalnames.cpp never defines it, so no
//  library of Qt offers it (the linker refused it on every system).
//  The ritual now decodes the UTF-8 text, calls the QStringView
//  overload Qt does export, and gives its answer back as UTF-8.
#include <QtQml/private/qtqmlglobal_p.h>
#include <QtQml/QtQml>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQml/private/qqmlsignalnames_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qstringview.h>
#include <QtCore/qstring.h>
#include <QtCore/qanystringview.h>

//  QString QQmlSignalNames::propertyNameToChangedSignalName(QStringView
//      property)
extern "C" Q_DECL_EXPORT
QString *ritual_ZN15QQmlSignalNames31propertyNameToChangedSignalNameE11QStringView(
    const QString *property) {
  return new QString(
      QQmlSignalNames::propertyNameToChangedSignalName(
          QStringView(*property)));
}

//  QString QQmlSignalNames::propertyNameToChangedHandlerName(QStringView
//      property)
extern "C" Q_DECL_EXPORT
QString *ritual_ZN15QQmlSignalNames32propertyNameToChangedHandlerNameE11QStringView(
    const QString *property) {
  return new QString(
      QQmlSignalNames::propertyNameToChangedHandlerName(
          QStringView(*property)));
}

//  QString QQmlSignalNames::signalNameToHandlerName(QAnyStringView signal)
extern "C" Q_DECL_EXPORT
QString *ritual_ZN15QQmlSignalNames23signalNameToHandlerNameE14QAnyStringView(
    const QString *signal) {
  return new QString(
      QQmlSignalNames::signalNameToHandlerName(
          QAnyStringView(*signal)));
}

//  bool QQmlSignalNames::isChangedHandlerName(QStringView signalName)
extern "C" Q_DECL_EXPORT
bool ritual_ZN15QQmlSignalNames20isChangedHandlerNameE11QStringView(
    const QString *signalName) {
  return QQmlSignalNames::isChangedHandlerName(QStringView(*signalName));
}

//  bool QQmlSignalNames::isChangedSignalName(QStringView signalName)
extern "C" Q_DECL_EXPORT
bool ritual_ZN15QQmlSignalNames19isChangedSignalNameE11QStringView(
    const QString *signalName) {
  return QQmlSignalNames::isChangedSignalName(QStringView(*signalName));
}

//  bool QQmlSignalNames::isHandlerName(QStringView signalName)
extern "C" Q_DECL_EXPORT
bool ritual_ZN15QQmlSignalNames13isHandlerNameE11QStringView(
    const QString *signalName) {
  return QQmlSignalNames::isHandlerName(QStringView(*signalName));
}

//  QString QQmlSignalNames::addPrefixToPropertyName(QStringView prefix,
//      QStringView propertyName)
extern "C" Q_DECL_EXPORT
QString *ritual_ZN15QQmlSignalNames23addPrefixToPropertyNameE11QStringViewS0_(
    const QString *prefix,
    const QString *propertyName) {
  return new QString(
      QQmlSignalNames::addPrefixToPropertyName(
          QStringView(*prefix),
          QStringView(*propertyName)));
}

//  QQmlSignalNames::~QQmlSignalNames()
extern "C" Q_DECL_EXPORT
void ritual_ZN15QQmlSignalNamesD1Ev(QQmlSignalNames *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QQmlSignalNames::QQmlSignalNames()
extern "C" Q_DECL_EXPORT
QQmlSignalNames *ritual_ZN15QQmlSignalNamesC1Ev() {
  return new QQmlSignalNames();
}

//  QQmlSignalNames::QQmlSignalNames(const QQmlSignalNames &other)
extern "C" Q_DECL_EXPORT
QQmlSignalNames *ritual_ZN15QQmlSignalNamesC1ERKS_(
    const QQmlSignalNames *other) {
  return new QQmlSignalNames(*other);
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qbytearray.h>

//  QByteArray
//      QQmlSignalNames::propertyNameToChangedSignalName(QUtf8StringView
//      property)
extern "C" Q_DECL_EXPORT
QByteArray *ritual_ZN15QQmlSignalNames31propertyNameToChangedSignalNameE20QBasicUtf8StringViewILb0EE(
    const QUtf8StringView *property) {
  return new QByteArray(
      QQmlSignalNames::propertyNameToChangedSignalName(
          *property));
}

//  std::optional<QString>
//      QQmlSignalNames::changedSignalNameToPropertyName(QStringView
//      changeSignal)
extern "C" Q_DECL_EXPORT
std::optional<QString> *ritual_ZN15QQmlSignalNames31changedSignalNameToPropertyNameE11QStringView(
    const QString *changeSignal) {
  return new std::optional<QString>(
      QQmlSignalNames::changedSignalNameToPropertyName(
          QStringView(*changeSignal)));
}

//  std::optional<QByteArray>
//      QQmlSignalNames::changedSignalNameToPropertyName(QUtf8StringView
//      changeSignal)
extern "C" Q_DECL_EXPORT
QByteArray *ritual_ZN15QQmlSignalNames31changedSignalNameToPropertyNameE20QBasicUtf8StringViewILb0EE(
    const QUtf8StringView *changeSignal) {
  return [](std::optional<QByteArray> given) -> QByteArray * {
    return given ? new QByteArray(std::move(*given)) : nullptr;
  }(
      QQmlSignalNames::changedSignalNameToPropertyName(
          *changeSignal));
}

//  std::optional<QString>
//      QQmlSignalNames::changedHandlerNameToPropertyName(QStringView
//      handler)
extern "C" Q_DECL_EXPORT
std::optional<QString> *ritual_ZN15QQmlSignalNames32changedHandlerNameToPropertyNameE11QStringView(
    const QString *handler) {
  return new std::optional<QString>(
      QQmlSignalNames::changedHandlerNameToPropertyName(
          QStringView(*handler)));
}

//  std::optional<QByteArray>
//      QQmlSignalNames::changedHandlerNameToPropertyName(QUtf8StringView
//      handler)
extern "C" Q_DECL_EXPORT
QByteArray *ritual_ZN15QQmlSignalNames32changedHandlerNameToPropertyNameE20QBasicUtf8StringViewILb0EE(
    const QUtf8StringView *handler) {
  return [](std::optional<QByteArray> given) -> QByteArray * {
    return given ? new QByteArray(std::move(*given)) : nullptr;
  }(
      QQmlSignalNames::changedHandlerNameToPropertyName(
          *handler));
}

//  std::optional<QString>
//      QQmlSignalNames::handlerNameToSignalName(QStringView handler)
extern "C" Q_DECL_EXPORT
std::optional<QString> *ritual_ZN15QQmlSignalNames23handlerNameToSignalNameE11QStringView(
    const QString *handler) {
  return new std::optional<QString>(
      QQmlSignalNames::handlerNameToSignalName(
          QStringView(*handler)));
}

//  std::optional<QString>
//      QQmlSignalNames::changedHandlerNameToSignalName(QStringView
//      changedHandler)
extern "C" Q_DECL_EXPORT
std::optional<QString> *ritual_ZN15QQmlSignalNames30changedHandlerNameToSignalNameE11QStringView(
    const QString *changedHandler) {
  return new std::optional<QString>(
      QQmlSignalNames::changedHandlerNameToSignalName(
          QStringView(*changedHandler)));
}

//  std::optional<QString>
//      QQmlSignalNames::badHandlerNameToSignalName(QStringView handler)
extern "C" Q_DECL_EXPORT
std::optional<QString> *ritual_ZN15QQmlSignalNames26badHandlerNameToSignalNameE11QStringView(
    const QString *handler) {
  return new std::optional<QString>(
      QQmlSignalNames::badHandlerNameToSignalName(
          QStringView(*handler)));
}

//  a std::optional<QString> a ritual of QQmlSignalNames gave
extern "C" Q_DECL_EXPORT
void ritual_drop_QQmlSignalNames__std_optional_QString(
    std::optional<QString> *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QQmlSignalNames, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QQmlSignalNames() {
  return new QMetaType(QMetaType::fromType<QQmlSignalNames>());
}
