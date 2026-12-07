//  Written by dev_tooling.RitualGenerator from the records of
//  QtNetworkAuth/6.12.0/QtNetworkAuth/private/qoauth1_p.h, Qt 6.12.0.
//  Changes made here are lost.
#include <QtCore/private/qglobal_p.h>
#include <QtNetworkAuth/QtNetworkAuth>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtNetworkAuth/private/qoauth1_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QOAuth1Private::OAuth1KeyString::~OAuth1KeyString()
extern "C" Q_DECL_EXPORT
void ritual_ZN14QOAuth1Private15OAuth1KeyStringD1Ev(
    QOAuth1Private::OAuth1KeyString *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QOAuth1Private::OAuth1KeyString::OAuth1KeyString()
extern "C" Q_DECL_EXPORT
QOAuth1Private::OAuth1KeyString *ritual_ZN14QOAuth1Private15OAuth1KeyStringC1Ev() {
  return new QOAuth1Private::OAuth1KeyString();
}

//  QOAuth1Private::OAuth1KeyString::OAuth1KeyString(const
//      QOAuth1Private::OAuth1KeyString &other)
extern "C" Q_DECL_EXPORT
QOAuth1Private::OAuth1KeyString *ritual_ZN14QOAuth1Private15OAuth1KeyStringC1ERKS0_(
    const QOAuth1Private::OAuth1KeyString *other) {
  return new QOAuth1Private::OAuth1KeyString(*other);
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QOAuth1Private::OAuth1KeyString, as QMetaType::fromType
//      gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QOAuth1Private_OAuth1KeyString() {
  return new QMetaType(QMetaType::fromType<QOAuth1Private::OAuth1KeyString>());
}
