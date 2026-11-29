//  Written by dev_tooling.RitualGenerator from the records of
//  QtNetworkAuth/6.12.0/QtNetworkAuth/private/qoauth1_p.h, Qt 6.12.0.
//  Changes made here are lost.
#include <QtCore/6.12.0/QtCore/private/qglobal_p.h>
#include <QtNetworkAuth/QtNetworkAuth>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtNetworkAuth/6.12.0/QtNetworkAuth/private/qoauth1_p.h>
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
